# Layer C：LLM 世界知识先验与校准（独立调研报告）

状态：2026-11-27，独立阶段（未读其他 layer 报告）。对应 `proposal_draft.md` §4。
数据与脚本：本报告的所有数字来自 scratchpad 中的分析脚本（见 §11），没有改动项目代码，没有调用付费 API；新增的 LLM 数据全部来自本机 Ollama 上的 llama3.1:8b（Q4_K_M）。

---

## 0 结论先行

1. **分工可以成立，但要换一个被估计的对象。** v4 里与世界知识有关的四个 item 量（`local_mean`、`acceptance`、`disputability`、`kappa`）都可以从**同一个**分布推出来：德国成年人对 *p* 的一阶同意度在各社群里的分布 P(x | 社群)。均值给 `local_mean` 和 `acceptance`，社群内离散度给 `kappa`，社群间方差占比（ICC）给 `disputability`。LLM 只需要提供这一个分布，人类 norming 也只需要测这一个分布，原则上不需要为每个量设计一套提示词，也不引入新的潜变量（§1.3）。
2. **现有 pilot 测的不是这个对象。** 人类 norming 问的是"这句话在社会上被认为有多公认"（元感知，二阶量）；评分者个人均值的 SD 达 10.6 分，去掉这部分量表使用偏移后各话题 SD 降低 2–5 分；LLM 在温度 1 下的采样 SD 是模型自身的不确定性，不是人群分歧。所以"方差压缩一半"这个结论成立，但两边比的都不是 pragmatic controversy（§3.2）。
3. **pilot 的均值偏差与方差压缩**（llama3.1:8b，原 pilot 提示词，8 个话题，每话题 15 次）：平均偏差 +7.6 分（中位 +4.4），最大是 Ernährung（+30.1）和 Klimawandel（+18.5），唯一负偏差是 Lokalkauf（−9.9）；LLM/人类 SD 比中位 0.45（合并 0.54）。r = .53，ρ = .67，但 8 个点的 Fisher 95% CI 是 [−.28, .90]。**留一交叉验证下，校准后的 LLM 预测（MAE 11.0）不比"用其余 7 个话题的人类均值"（MAE 10.3）好**，也就是说这一轮 pilot 在 item 层面还没有提供可用信息（§3.1）。
4. **结果随提示格式大幅摆动。** 本机用同一个 8B 模型试了 13 种引出方式：与人类实验逐字一致的措辞给出 r = .73、留一 MAE 8.8，同一问题只改对话模板和预填就降到 r = .49、留一 MAE 14.6；13 种方式中 5 种的留一 MAE 低于总体均值基线 10.3。token 分布与口头回答几乎没有差别。persona 采样只带年龄和学历时几乎不增加离散度（persona 间方差占 2%）；加上政治倾向后离散度升到人类 SD 的约 0.6，但模型编造了一个人类数据里没有的年龄梯度（§3.3）。
5. **人类 item 的 SD 几乎完全由均值决定。** 8 个话题的 SD/√(m(100−m)) 都在 0.39–0.47 之间，r(均值, SD) = −.87。在当前 item 集里，"人群内部分歧"没有超出有界量表的 item 特定信息，一个全局集中度参数就够了。这对 v4 的全局 `kappa` 是支持，对"让 LLM 给 item 层面的分歧度"是一个警告（§3.2）。
6. **校准集大小的模拟结论**：在 pilot 估计的映射（logit 尺度斜率 b ≈ 0.6，残差 τ ≈ 0.55）下，30–40 个 item × 40 名评分者就能把斜率的 SE 压到 0.08–0.13，新 item 的预测误差只比"已知真实映射"大 3–5%；再多 item 收益很小。**瓶颈是 τ，不是校准集大小**：τ = 0.55 logit 在 *p* ≈ .75 处约等于 ±10 分。固定总评分数时，多 item、少评分者更划算（§4.4）。
7. **v4 对 `disputability` 最敏感，而 pilot 根本没测它。** 在 v4 默认参数下，P(*ja*) 在 *d* 从 0.1 到 0.9 时从 .19 降到 .08（acceptance = .75），而 acceptance 在 .45 到 .90 间变化带来的差别在低 *d* 时只有 .13→.19。校准资源应该先给 *d*（§5.2）。
8. **端到端基线和语料检验都可做，但各有一个硬伤**：端到端基线可能被"*ja* 的语言学"污染（本机 8B 模型只会把 *ja* 说成"确认小品词"并编造文献，污染很浅；大模型需要逐个探针，§7）。本机的端到端小测里，*ja* 的话题差异反而被端到端 LLM 抓住（r = .69），*soviel ich weiß* 的话题差异只有世界知识能解释（人类接受度 r = −.77，端到端 .10），两种信息源各管一块（§6.3）；语料检验的主要混杂是话语关系（*ja* 偏好出现在理由句里，Viesel 2015 的关系论元）和议会语境中的策略性使用（§8）。

---

## 1 任务界定：需要的量与 v4 变量的对应

### 1.1 需求清单

| 量 | 记号 | 在 v4 里的位置 | 谁来提供 |
|---|---|---|---|
| H 已经知道 *p* 的概率 | P(K_H p) | 没有单独变量；体现在 H 信度 x_H 的先验 Beta(`local_mean`, `kappa`) 上 | LLM（一般知识）或语境操纵（私人事实） |
| 可争议度：社群之间的分歧空间 | *d* | `Params.disputability`（**全局**参数） | LLM persona 分组 + 人类分组 norming |
| 德国社会的公众接受度 | *a* | `Context.acceptance` | LLM + 人类 norming |
| 社群内部的离散度（pragmatic controversy） | κ（以及 `local_mean`） | `Params.kappa`（全局）、`Context.local_mean` | 人类 norming 为主，LLM 仅作补充 |
| 可感知性 | π | 没有；目前并入"无争议"（A8） | 语境操纵；语料里需要标注 |
| 说话人权威 | ω | 没有；目前并入 *d*（两只猫的例子） | 语境操纵；语料里需要标注 |

### 1.2 两类量要分开

前四个是**命题层面的群体量**，在"德国成年人"这个总体上有确定的值，LLM 可以试着估计，人类 norming 可以测。后两个是**语境层面的量**：同一个 *p* 在"窗外飞过齐柏林飞艇"和"我在新闻里看到"两种语境下可感知性不同；"我们有两只猫"的权威性来自说话人与命题的关系，不来自世界知识。这两个量在实验里应该操纵，不应该让 LLM 估。只有在语料检验（§8）中，它们才需要逐句标注；那是**标注任务**，不是世界知识先验，校准方式也不同（需要人工标注的一致性数据，而不是人群 norming）。

**[待定]** 是否同意把 π、ω 排除在 LLM 先验之外，只在语料检验中作为 LLM 标注？

### 1.3 一个分布推出四个量（我们的提议）

设德国成年人分属社群 c = 1..C（政治阵营、东西部、年龄段等），社群权重 w_c，个体对 *p* 的一阶同意度 x 在社群 c 内服从 Beta(μ_c κ_c, (1 − μ_c) κ_c)。那么：

- 公众接受度 *a* = Σ_c w_c μ_c；
- 某个社群的 `local_mean` = μ_c（陌生人语境下取 *a*）；
- 社群内离散度 = κ_c（若 κ_c 近似相等，就是 v4 的全局 `kappa`）；
- 可争议度 *d* = Var_c(μ_c) / [Var_c(μ_c) + E_c(μ_c(1 − μ_c)/(κ_c + 1))]，即社群间方差占总方差的比例（ICC）。

这个定义有三个好处。第一，它把 v4 里 `disputability` 的文字定义（"*p* 在社群之间有多少分歧空间"，`commitment_v4.py` D1）直接写成了一个可测的量，而不是一个手设参数。第二，它不需要为 *d* 单独发明一个提示词（"这句话有多大争议"）。本机测试中这种直接问法与人类接受度的相关反而最高（r = −.86），但这恰恰说明它测到的主要是反向的接受度，而不是社群之间的分歧（§3.3）。第三，人类 norming 只要多收集一个分组变量（政治倾向、地区），就能用同一组数据校准全部四个量。

v4 里的 G3（H 自己的社群对公众的证据权重为 1 − *d*）在这个定义下有了一个直接的解释：社群间方差占比越高，一个社群的均值对总体均值越不具代表性。这一点是我们自己的推导，文献里没有现成说法。

**[弱点]** 社群划分本身是一个选择。划得越细，ICC 越大。需要事先固定一个划分（例如 GLES 式的左右自我定位五档 × 东西部），并把它当作模型的一部分报告。
**[弱点]** 人类 norming 目前问的是"有多公认"（元感知），不是"你是否同意"（一阶信念）。§1.3 的对象需要后者。两者都要收：一阶同意度给 μ_c 和 κ_c，元感知给 H 对公众的估计（也就是 v4 里 *bekanntlich* 的锚点）。

---

## 2 文献综述

### 2.1 LLM 作为概率认知模型的先验或世界模型

| 文献 | 做了什么 | 与本项目的关系 |
|---|---|---|
| Wong, Grand, Lew, Goodman, Mansinghka, Andreas & Tenenbaum (2023), *From word models to world models*, arXiv:2306.12672 | LLM 把自然语言翻译成概率程序（Church），推理由概率程序完成 | 分工原则最接近：LLM 负责"意义 → 形式化世界知识"，推理在 LLM 之外。区别是他们让 LLM 产出程序结构，我们只让它产出数值先验 |
| Zhu & Griffiths (2024), *Eliciting the priors of large language models using iterated in-context learning*, arXiv:2406.01860；CogSci 2025 版本 DOI 10.48448/1e7k-we48 | 用迭代学习（Markov chain Monte Carlo with people 的 LLM 版本）提取 LLM 对日常量（寿命、电影票房等）的先验，与人类先验比较 | 给了一种**不直接问数字**的分布式引出方法。对我们的启示是：直接问"多少比例的人同意"得到的是一个点，迭代学习得到的是一个分布 |
| Franke, Tsvilodub & Carcassi (2024), *Bayesian statistical modeling with predictors from LLMs*, arXiv:2406.09012 | 把 LLM 的输出作为贝叶斯统计模型的预测变量，讨论 item 层面与群体层面的拟合，指出 LLM 的 item 层面预测远不如聚合层面 | 与本层设计最直接相关，而且来自合作者 Franke 的组。其核心警告和我们的 pilot 结果一致（§3.1） |
| Tsvilodub, Franke & Carcassi (2024), *Cognitive modeling with scaffolded LLMs*, arXiv:2407.03805 | 用 LLM 生成 RSA 的备选话语，推理仍由 RSA 结构完成 | LLM + RSA 混合的先例；那里 LLM 提供备选集，这里提供世界知识 |
| Tsvilodub, Carcassi & Franke (2026), *Computational models of pragmatic reasoning with flexible generation of meaning and expression alternatives*, arXiv:2607.18443 | SAGE 框架：LM 作 proposer（生成备选）和 evaluator（评估语义、典型性），选择步骤由认知模型的规则完成；用 ablation 和基线比较评估，发现 LM proposer 可靠；LM evaluator 更擅长给直觉判断，不擅长给理论或形式化的度量 | 与本层分工同构：LLM 在模块里，推理在模块外。我们的世界知识先验相当于他们的 evaluator；"直觉判断好、形式度量差"提示：问"多少人同意"这样的直觉量应当比问"可争议度"这样的理论量可靠。§3.3 的 8 个话题上，"有多大争议"反而与人类接受度最相关，但它很可能只是一个反向的接受度，所以不构成反例 |
| Lipkin, Wong, Grand & Tenenbaum (2023), *Evaluating statistical language models as pragmatic reasoners*, arXiv:2305.01020 | 在 RSA 式框架里测 LLM 对分级形容词等的语用推理 | 说明 LLM 可以做部分语用推理，所以端到端基线不是稻草人（§6） |
| Hu, Floyd, Jouravlev, Fedorenko & Gibson (2023), ACL, DOI 10.18653/v1/2023.acl-long.230 | 细粒度比较人和 LM 的语用理解，LM 在依赖社会预期的现象上较弱 | 端到端基线的预期失败点 |
| Hu & Levy (2023), *Prompting is not a substitute for probability measurements in large language models*, EMNLP, DOI 10.18653/v1/2023.emnlp-main.306 | 元语言提示（问模型"哪个更好"）低估了模型通过概率表现出来的知识 | 支持用 token 概率而不是只用文字回答；但我们要的是"人群分布"而不是模型自己的语言知识，所以结论不能直接搬（§2.3） |
| Capstick, Krishnan & Barnaghi (2025), *AutoElicit*, ICML，arXiv:2411.17284 | 用 LLM 为预测模型引出专家先验，再用数据更新 | 方法上和我们的"LLM 先验 + 人类似然"同构 |
| Binz & Schulz (2023), PNAS, DOI 10.1073/pnas.2218523120 | 用认知心理学范式测 GPT-3 | 背景：LLM 作为被试的早期系统测试 |

### 2.2 LLM 作为模拟受访者：已知偏差

| 文献 | 主要发现 | 对本项目意味着什么 |
|---|---|---|
| Argyle, Busby, Fulda, Gubler, Rytting & Wingate (2023), *Out of one, many*, Political Analysis, DOI 10.1017/pan.2023.2 | 用美国受访者的人口学背景作 persona，GPT-3 的投票和态度分布与 ANES 高度相关（"algorithmic fidelity"） | persona 采样的出发点；但其高相关主要在党派认同强决定的问题上 |
| Santurkar, Durmus, Ladhak, Lee, Liang & Hashimoto (2023), *Whose opinions do language models reflect?*, ICML, arXiv:2303.17548 | 指令微调后的模型意见分布偏向自由派、高学历群体，且分布变窄 | 均值偏移的方向可预期：环保、健康类命题被高估（对应 Plastik、Klimawandel、Ernährung） |
| Durmus et al. (2023), *Towards measuring the representation of subjective global opinions in language models*, arXiv:2306.16388 | 跨国意见调查中，模型默认更接近美国和部分西欧国家；用国家提示可以部分移动，但会落入刻板印象 | "德国社会"这个提示能移动多少需要实测 |
| Dillion, Tandon, Gu & Gray (2023), *Can AI language models replace human participants?*, TiCS, DOI 10.1016/j.tics.2023.04.008 | GPT-3.5 的道德判断与人类均值 r ≈ .95；作者也列出替代的边界 | 在均值层面很乐观；我们关心的是分布与 item 残差 |
| Aher, Arriaga & Kalai (2023), *Using LLMs to simulate multiple humans*, ICML, arXiv:2208.10264 | "Turing experiments"：复现经典实验；大模型出现"超精确"失真（wisdom of crowds 估计过于准确） | 一种方差压缩的来源：模型给出"正确答案"，而不是人群的分布 |
| Bisbee, Clinton, Dorff, Kenkel & Larson (2024), *Synthetic replacements for human survey data?*, Political Analysis, DOI 10.1017/pan.2024.5 | 合成样本的均值看似合理，但方差显著小于真实调查，回归系数会失真，且结果随提示和时间变化 | 我们 pilot 的方差压缩（0.45）与之吻合；他们的"随时间变化"意味着要固定模型版本 |
| Wang, Morgenstern & Dickerson (2025), Nature Machine Intelligence, DOI 10.1038/s42256-025-00986-z | 用 persona 替代人类会"压平"群体内部差异，并把群体刻画成外群体眼中的样子 | persona 采样恢复的社群间方差可能是刻板印象式的，会高估 *d* [弱点] |
| Boelaert, Coavoux, Ollion & Petev (2025), *Machine bias*, Sociological Methods & Research, DOI 10.1177/00491241251330582 | 模型目前不能替代意见调查受访者：每个话题上偏差大、方差小，而偏差的方向在话题之间随机变化（"machine bias"） | 与 pilot 的模式完全一致：大多数话题偏高，Lokalkauf 偏低，且无法从话题内容预先知道方向。这意味着一个全局的线性映射吸收不了偏差，残差 τ 会很大 |
| Dominguez-Olmedo, Hardt & Mendler-Dünner (2024), *Questioning the survey responses of LLMs*, NeurIPS, DOI 10.52202/079017-1458 | 选项顺序和标签偏差主导了小模型的调查回答；纠正后分布趋于均匀 | 必须做选项/锚点的平衡，并检查纠偏后是否只剩噪声 |
| Tjuatja, Chen, Wu, Talwalkar & Neubig (2024), *Do LLMs exhibit human-like response biases?*, TACL, DOI 10.1162/tacl_a_00685 | LLM 对问卷措辞的敏感性与人类不同 | 我们的措辞效应（§3.3）是这一点的直接实例 |
| von der Heyde, Haensch & Wenz (2025), *Vox populi, vox AI? Using LLMs to estimate German vote choice*, Social Science Computer Review, DOI 10.1177/08944393251337014 | 按 2017 年 GLES 受访者构造合成样本，让 GPT-3.5 预测投票：偏向绿党和左翼党；能抓住"典型"选民的倾向，漏掉更复杂的投票因素 | 唯一直接针对德国社会的系统研究；方向与我们的 Klimawandel/Plastik 高估一致 |
| Hartmann, Schwenzow & Witte (2023), *The political ideology of conversational AI*, SSRN, DOI 10.2139/ssrn.4316084 | 用 Wahl-O-Mat 题目测 ChatGPT，得出亲环境、左翼自由派的倾向 | 同上，且用的是德国的题目 |
| AlKhamissi, ElNokrashy, AlKhamissi & Diab (2024), *Investigating cultural alignment of LLMs*, ACL, DOI 10.18653/v1/2024.acl-long.671 | 用目标文化的语言提问能提高文化对齐 | 支持用德语提问；可以把德语/英语提问的差别作为稳健性检验 |
| Park et al. (2024), arXiv:2411.10109（标题现为 *AI simulations grounded in rich self-reports increase accuracy and reduce distortion*，旧版题为 *Generative agent simulations of 1,000 people*） | 用两小时访谈构建个体 agent，复现个体在 GSS 上的回答，准确率接近个体两周后的自我一致性 | 说明 persona 的信息量决定 fidelity；我们只有年龄和学历，信息远远不够 |
| Meister, Guestrin & Hashimoto (2025), *Benchmarking distributional alignment of LLMs*, NAACL, DOI 10.18653/v1/2025.naacl-long.2 | 比较让模型直接说出分布、采样、token 概率三种方式，发现直接说出分布（verbalized distribution）往往比采样更贴近人群分布；模型"知道"分布但采样时表现不出来 | 对我们最有用的方法结论：问"多少比例的人同意"可能比温度采样更好 |

### 2.3 校准方法

**点估计的校准。** 机器学习里的标准做法是温度缩放或 Platt 式 logit 线性映射（Guo, Pleiss, Sun & Weinberger 2017, ICML, arXiv:1706.04599）。这里的"校准"是另一回事：不是让模型的置信度与它自己的正确率一致，而是把模型对一个总体量的估计映射到该总体量本身。形式上仍可用同一族映射：logit(θ_i) = a + b·logit(ℓ_i) + ε_i。

**口头表达 vs token 概率。** Kadavath et al.（2022, arXiv:2207.05221）显示基座模型的 token 概率在多选题上是校准的；Tian et al.（2023, EMNLP, DOI 10.18653/v1/2023.emnlp-main.330）和 Xiong et al.（2024, ICLR, arXiv:2306.13063）显示 RLHF 后模型的 token 概率变差，口头说出的置信度反而更好，但普遍过度自信、集中在 80–95 这样的"整数"上。Wang, Ma, Hu, Weber 等（2024, Findings of ACL, DOI 10.18653/v1/2024.findings-acl.441）发现指令微调模型的首 token 概率与文字回答经常不一致。对我们的 0–100 量表有一个技术上的便利：llama3 的分词器把 0–999 的数字都编成单个 token，所以首 token 的 top-k 概率直接给出一个 0–100 上的分布（§3.3 用了这一点）。Hu & Levy（2023）支持概率测量优于元语言提问，但那是对模型的语言知识而言；对"人群接受度"这种外部量，Meister et al.（2025）的结果反而偏向直接口头说出分布。两者并不矛盾，因为被测的东西不同。

**分层贝叶斯、人类数据作似然。** 与此最接近的统计框架有三支：
- *Prediction-powered inference*（Angelopoulos, Bates, Fannjiang, Jordan & Zrnic 2023, Science, DOI 10.1126/science.adi6000）：用少量有标签数据估计模型预测的偏差，再用大量无标签预测做有效推断。适用于聚合量（例如"在所有语料句子上，*ja* 率与已知度的斜率"）。
- *Design-based supervised learning*（Egami, Hinck, Stewart & Wei 2023, NeurIPS, DOI 10.52202/075280-3000）：随机抽一部分 item 做人工标注，保证下游回归无偏。
- *Mixed subjects design*（Broska, Howes & van Loon 2025, Sociological Methods & Research, DOI 10.1177/00491241251326865）：把 LLM 回答当作"可能有信息的观测"，与人类样本联合估计，并给出需要多少人类样本的功效分析。

三者共同点是：**人类标注 item 必须随机抽样**，不能挑选，否则校准映射在其余 item 上没有保证。这对我们选 norming item 的方式是一个硬约束（§4.3）。

**分布式引出。** Meister et al.（2025）比较了三种方式；Zhu & Griffiths（2024）的迭代学习是第四种。persona 采样（Argyle et al. 2023）是第五种，但 Wang et al.（2025）和 Bisbee et al.（2024）都说明它会压平组内差异。

**多模型集成。** Schoenegger, Tuminauskaite, Park, Bastos & Tetlock（2024, Science Advances, DOI 10.1126/sciadv.adp1528）显示 12 个 LLM 的中位预测在预测比赛中与人群相当。对我们的意义是：不同模型的偏差不完全相关，取中位或加权可以降低 τ（§4.4 显示 τ 才是瓶颈）。

**温度。** 我没有找到一篇专门研究"温度对人群分布模拟的影响"并能核实的论文 [未核实]。机制上很清楚：温度只缩放模型自身的输出分布，不引入人群异质性，所以温度 1 下的采样 SD 测的是模型的不确定性，不是人群分歧。本报告 §3.3 的数据与此一致。

### 2.4 LLM 预测人类的心理语言学评分

- Trott (2024), *Can large language models help augment English psycholinguistic datasets?*, Behavior Research Methods, DOI 10.3758/s13428-024-02337-z：GPT-4 对词汇相似性、语境化的感觉运动联想、象似性等评分与人类评分正相关，有时达到人类评分者间一致性的水平；把人类 norm 换成 LLM norm 后，统计模型中参数估计的符号不变，但个别情况下大小明显改变。
- Marjieh, Sucholutsky, van Rijn, Jacoby & Griffiths (2024), Scientific Reports, DOI 10.1038/s41598-024-72071-1：LLM 预测人类感知相似性判断，相关很高。
- Kauf et al. (2023), *Event knowledge in LLMs: the gap between the impossible and the unlikely*, Cognitive Science, DOI 10.1111/cogs.13386：LLM 区分"不可能"事件很好，区分"可能但不太可能"事件明显差。我们的 item 多数落在后一类（"overwiegend pflanzliche Ernährung fördert die Gesundheit"），所以预期 τ 较大。
- Trott, Jones, Chang, Michaelov & Bergen (2023), *Do large language models know what humans know?*, Cognitive Science, DOI 10.1111/cogs.13309：LLM 对他人信念状态的敏感性高于随机但低于人类。与 P(H 知道 *p*) 这个量最接近的一项研究。

我没有找到直接用 LLM 估计"一个命题在某个人群中是不是常识（common knowledge）"并与人类 norming 系统比较的工作 [未核实：可能存在，但检索未果]。如果确实没有，这一层本身就是一个小的方法贡献。

---

## 3 现有 pilot 的再分析

### 3.1 原 pilot：llama3.1:8b，15 次采样/话题

（gpt-4.1-mini 那一轮的 120 行全部为空，没有可分析的数据；脚本中 `ask_openai` 失败被 `except` 吞掉后写入 `None`，从日志看应是 API key 或网络问题。）

| 话题 | LLM 均值 | LLM SD | 人类均值 | 人类 SD | 偏差 | SD 比 |
|---|---|---|---|---|---|---|
| Ernährung | 74.6 | 9.9 | 44.5 | 22.0 | +30.1 | 0.45 |
| Klimawandel | 90.1 | 7.4 | 71.6 | 18.8 | +18.5 | 0.39 |
| Lokalkauf | 63.4 | 18.5 | 73.3 | 17.1 | −9.9 | 1.09 |
| Stadtverkehr | 77.2 | 9.2 | 73.8 | 20.7 | +3.4 | 0.44 |
| Digitalisierung | 82.3 | 8.0 | 79.2 | 17.1 | +3.1 | 0.47 |
| Schlaf | 91.7 | 6.7 | 84.5 | 16.2 | +7.1 | 0.41 |
| Plastik | 88.2 | 7.8 | 84.6 | 16.1 | +3.6 | 0.48 |
| Sport | 92.4 | 4.9 | 87.1 | 15.7 | +5.3 | 0.31 |

- **均值偏差**：平均 +7.6，中位 +4.4，MAE 10.1。偏差集中在两个最有政治/生活方式色彩的命题上（Ernährung、Klimawandel），方向与 Santurkar et al.（2023）、Hartmann et al.（2023）、von der Heyde et al.（2025）报告的亲环境、亲进步偏向一致。
- **方差压缩**：SD 比中位 0.45，合并 0.54。Lokalkauf 的 1.09 来自一个离群回答（8 分）；用 MAD 衡量时 Lokalkauf 的 LLM 离散度是 0。LLM 回答高度离散化：118 个有效回答只用了 14 个不同的数，其中 95、70、90、80 占 77%。
- **相关**：r = .53，ρ = .67。去掉 Ernährung 后 r = .61，ρ = .57。8 个点的 Fisher 95% CI 是 [−.28, .90]；对 item 做自助法，r 的 95% 区间是 [.14, .97]；只重抽评分者和 LLM 样本（item 固定），区间是 [.35, .69]。也就是说，相关的不确定性几乎全部来自 item 太少，而不是每个 item 的测量噪声（人类 split-half 信度 .98，Spearman-Brown .99）。
- **校准映射**：logit 尺度 OLS，logit(h) = 0.15 + 0.61·logit(ℓ)，斜率 SE 0.30，残差 SD 0.57。原尺度 h = 16.6 + 0.71·ℓ，残差 SD 12.5 分。
- **留一交叉验证**（关键结果）：

| 预测方法 | 留一 MAE（分） |
|---|---|
| LLM 原始值 | 10.1 |
| LLM 经线性校准（在其余 7 个上估计 a、b） | 11.0 |
| 不用 LLM，直接用其余 7 个话题的人类均值 | 10.3 |

在这 8 个话题上，原 pilot 的 LLM 输出对 item 层面的公众接受度没有超出"总体均值"的预测力。这与 Franke, Tsvilodub & Carcassi（2024）关于 LLM 预测在 item 层面弱、在聚合层面强的结论一致。

- **下游检验**：生产实验（`data/production_exp.csv`，640 个关键试次，每话题 80 个）里，话题层面的 *soviel ich weiß* 选择率与人类接受度的相关是 r = −.77，与 pilot LLM 接受度的相关只有 r = −.21；*bekanntlich* 两者相近（.64 vs .61）。如果现在把人类 norming 换成 pilot LLM 先验，v4 对"hedge 随争议上升"（P4）在 item 层面的支撑会大幅减弱。

### 3.2 方差压缩比较的到底是什么

把 LLM 采样 SD 和人类 SD 相除，隐含的假设是两者都在度量"人群对 *p* 的分歧"。这两个假设都不成立：

1. **人类 SD 混有量表使用差异。** 102 名评分者每人评 8 个话题；评分者个人均值的 SD 是 10.6 分。去掉评分者偏移后，各话题的 SD 从 15.7–22.0 降到 11.4–18.1。
2. **人类问题是元感知。** 题目是"Wie sehr gilt diese Aussage Ihrer Meinung nach als allgemein anerkannt?"，评分者在估计**社会**的接受度。即使所有评分者对 *p* 的一阶信念相同，他们对"社会怎么看"的估计也可以不同；反过来，一阶信念高度分化的命题，元感知可以很一致（大家都知道它有争议）。所以人类 SD 既不是 κ，也不是 *d*。
3. **LLM 采样 SD 是模型自身的不确定性。** 温度 1 下的重复采样从同一个条件分布里抽样，没有人群异质性进入。它更接近"一个评分者重测的波动"，而不是"不同评分者之间的差别"。
4. **人类 SD 几乎完全由均值决定。** SD/√(m(100 − m)) 在 8 个话题上是 0.42、0.44、0.42、0.39、0.45、0.45、0.47、0.47，r(均值, SD) = −.87。按 Beta 分布的关系 SD = √(m(1 − m)/(φ + 1))，这意味着一个全局精度 φ ≈ 4.2 就能解释全部 8 个话题的离散度。LLM 这边 r(均值, SD) = −.92，但 r(LLM SD, 人类 SD) 只有 .15。

结论：pilot 里"方差压缩一半"作为一个描述是对的，但它不能用来校准 pragmatic controversy。要校准 κ 和 *d*，需要 §1.3 的一阶同意度分布和分组信息。在当前 item 集上，item 特定的离散度信息很少（第 4 点），一个全局 κ 就够；item 特定的信息主要应该来自 *d*（社群间差异），而 *d* 必须有分组数据才测得到。

**[弱点]** 当前 8 个 item 是为实验挑选的、大多"无争议"的命题（7 个在 70–87 之间）。在一个更分散、包含真正有争议命题（移民、核能、性别语言）的 item 集上，item 特定的离散度可能重要得多。第 4 点不能外推。

### 3.3 本机补充实验（llama3.1:8b，免费，本地）

目的有三个：(1) 措辞和读出方式（口头回答 vs 首 token 分布）对结果有多大影响；(2) 除了"有多公认"之外，"多少比例的人认为正确"（share）、"一般人是否已经知道"（known）、"有多大争议"（dispute）三个问题能给出什么；(3) persona 采样能否恢复人群离散度。全部用 llama3.1:8b，8 个 norming 话题，温度 1。口头回答每格 10–20 次；首 token 分布利用 llama3 分词器把 0–100 编成单 token 的特点，从 top-20 logprobs 直接读出（数字 token 的概率质量 0.6–1.0）。persona 条件用 norming 实验中 102 名真实评分者的年龄和学历（`persona_demo`），或再随机加上地区和政治倾向（`persona_rich`），每个 persona 每个话题 1 次调用。

**表 3.3a**：各引出方式对人类 norming 均值的预测（8 个话题；"留一 MAE"在原尺度上对其余 7 个话题拟合线性映射后预测留出话题；不用 LLM、直接用其余 7 个话题的人类均值，留一 MAE = 10.3）

| 引出方式 | r | ρ | 留一 MAE | 平均偏差 | r(·, 人类 SD) | r(·, *sviw* 率) |
|---|---|---|---|---|---|---|
| 原 pilot（"in der deutschen Gesellschaft"，口头） | 0.53 | 0.67 | 12.6 | +7.6 | -0.43 | -0.21 |
| 人类措辞，默认模板，口头 | 0.73 | 0.81 | 8.8 | +6.1 | -0.63 | -0.38 |
| 人类措辞，默认模板，token 分布 | 0.68 | 0.86 | 8.9 | +5.3 | -0.60 | -0.31 |
| 人类措辞 + persona（年龄、学历），token | 0.66 | 0.88 | 9.9 | +7.3 | -0.59 | -0.38 |
| 人类措辞 + persona（+ 地区、政治倾向），token | 0.58 | 0.79 | 9.4 | +1.2 | -0.54 | -0.25 |
| 人类措辞，raw 模板 + 预填，口头 | 0.49 | 0.36 | 14.6 | +12.8 | -0.30 | -0.15 |
| 人类措辞，raw 模板 + 预填，token | 0.55 | 0.67 | 13.1 | +12.7 | -0.41 | -0.21 |
| share：多少比例的人认为正确，口头 | 0.69 | 0.38 | 11.1 | +10.2 | -0.58 | -0.52 |
| share，token | 0.69 | 0.33 | 11.3 | +10.6 | -0.58 | -0.54 |
| known：一般人是否已知，口头 | 0.44 | 0.43 | 16.0 | +2.9 | -0.25 | -0.14 |
| known，token | 0.52 | 0.48 | 14.1 | +5.0 | -0.36 | -0.21 |
| dispute：有多大争议，口头 | -0.86 | -0.69 | 8.2 | — | 0.78 | 0.51 |
| dispute，token | -0.50 | -0.43 | 10.5 | — | 0.61 | 0.24 |
| 本机 12 个变体等权集成（z 分数） | 0.67 | 0.79 | 10.6 | — | -0.57 | -0.35 |
| 人类 norming 本身（参照） | 1.00 | 1.00 | — | — | -0.88 | -0.77 |

（本表的映射在原尺度上拟合，所以原 pilot 的留一 MAE 是 12.6；§3.1 在 logit 尺度上拟合得到 11.0，结论相同。）

读法：
- **没有一个变体稳定地胜过"总体均值"基线。** 13 个变体中有 5 个的留一 MAE 低于 10.3（人类措辞口头 8.8、token 8.9，两种 persona 9.4、9.9，dispute 口头 8.2），其余在 10.5–16.0 之间。8 个话题上这些差别本身也不显著。
- **同一个问题、同一个模型，格式的小改动就能让结果大幅变化。** 人类措辞的同一个问题，用默认对话模板时 r = .73、留一 MAE 8.8；改为 raw 模板并预填"Zahl:"后 r = .49、留一 MAE 14.6，平均偏差从 +6 升到 +13。这与 Tjuatja et al.（2024）和 Dominguez-Olmedo et al.（2024）的发现一致，也意味着任何单一提示的结果都要当作一次抽样，提示改写的方差必须进入校准模型（§4.3 的 k 下标）。
- **token 分布与口头回答几乎一样。** 同一提示下两者的话题均值高度一致，留一 MAE 差别不超过 2 分；token 分布的 SD 比口头采样的 SD 略大，但仍只有人类 SD 的 0.3–0.5。在这个 8B 指令模型上，Hu & Levy（2023）所说的"概率测量优于提示"没有体现出来；可能是因为这里要的是人群量而不是模型自身的语言知识（§2.3）。
- **"有多大争议"（dispute）与人类接受度的相关最高（r = −.86），与人类 SD 的相关也最高（r = .78）。** 但在当前 item 集中人类 SD 几乎由均值决定（§3.2），所以这只说明 dispute 是一个反向的接受度估计，不能说明它测到了社群之间的分歧。要检验它是否测到 *d*，需要一个"接受度相同、社群分歧不同"的 item 集。
- **known 最差**（留一 MAE 14–16），符合预期：它问的是另一个量（"一般人是否已经知道并认为它正确"），人类 norming 没有测它，所以这里只能看出它与"有多公认"不是同一个量。
- **所有变体都高度相关**（话题均值的两两相关中位数 .85），等权集成后 r = .67、留一 MAE 10.6，没有改善。同一个模型的不同提示共享同一组偏差（例如都把 Ernährung 估成 70–80），集成要靠不同模型，而不是同一模型的不同提示。
- **下游检验**：话题层面的 *soviel ich weiß* 选择率与人类接受度 r = −.77；LLM 变体中最好的是 share（−.54）和 dispute（.51），其余在 −.14 到 −.38 之间。

**persona 采样**（8 个话题 × 102 个 persona × 2 种条件 = 1632 次调用）：

| | 只带年龄、学历（`persona_demo`） | 加地区、政治倾向（`persona_rich`） | 人类 |
|---|---|---|---|
| 混合分布 SD / 人类 SD（中位） | 0.49 | 0.62 | 1 |
| 其中 persona 之间的方差占比（中位） | 2% | 17% | — |
| 话题均值的平均偏差 | +7.3 | +1.2 | — |
| 同一评分者：persona 回答与其本人回答的残差相关 | .04 | — | — |
| 残差与年龄的相关 | .50 | — | .08 |
| 学历组残差（kein Abitur / Abitur / Bachelor / höher） | −3.2 / −0.3 / +0.3 / +1.5 | — | −3.6 / +2.8 / −0.8 / −1.9 |

- 只带人口学信息时，persona 几乎不改变回答：98% 的离散度仍是模型在同一 persona 内的不确定性。这对应 Park et al.（2024）的结论：persona 的信息量决定 fidelity，两个人口学变量远远不够。
- 加上政治倾向和地区后，离散度和均值都更接近人类（偏差从 +7 降到 +1），persona 间方差在 Klimawandel 和 Lokalkauf 上最大（persona 间 SD 10.4、10.6）。这是唯一一个明显减小均值偏差的操作，说明偏差部分来自模型默认采用了某一类人的视角（Santurkar et al. 2023）。
- 但 persona 的结构与人类不符：模型给年长的 persona 系统地更高的分数（r = .50），人类数据里这个关系几乎不存在（.08）；学历梯度在模型里单调，在人类数据里不单调。persona 与其所对应的真实评分者之间没有个体层面的对应（.04）。这正是 Wang, Morgenstern & Dickerson（2025）所说的"按外群体刻板印象刻画群体"。用 persona 估计 *d* 时，这种编造出来的群体差异会直接变成虚假的可争议度。

**小结**：在这个 8B 模型上，(1) 均值层面的信息有，但不稳定，高度依赖提示格式；(2) 离散度层面，无论是重复采样、token 分布还是只带人口学信息的 persona，都只能给出人类 SD 的 30–50%，且这部分几乎全部是模型自身的不确定性；加入政治倾向的 persona 能把社群间差异带进来，但其结构（年龄梯度）与人类数据不符。这三条都支持 §4 的设计：均值用多模型集成 + 校准，离散度用全局参数，社群间差异必须由人类分组数据校准。


---

## 4 校准设计

### 4.1 要估计的量（按优先级）

| 优先级 | 量 | 理由 |
|---|---|---|
| 1 | *d*（社群间方差占比） | v4 对它最敏感（§5.2）；目前是全局手设参数；pilot 没测 |
| 2 | *a*（公众接受度）及社群均值 μ_c | 进入 `acceptance` 和 `local_mean`；pilot 已有初步数据 |
| 3 | P(H 知道 *p*) | 只对一般知识类 *p* 有意义；私人事实（两只猫）由语境决定 |
| 4 | κ（社群内离散度） | 当前数据显示全局一个值就够（§3.2），先作为全局参数，用人类数据估计 |
| — | π（可感知性）、ω（说话人权威） | 实验操纵；仅在语料检验中由 LLM 标注，另行校准 |

### 4.2 提示词与引出方式

所有提示词只含**不带标记的命题**（bare 形式），永远不出现 *ja*、*bekanntlich*、*soviel ich weiß*，也不出现"Modalpartikel""Common Ground"这类词（§7）。

| 编号 | 对象 | 提示（德语，节选） | 读出方式 |
|---|---|---|---|
| Q1 | 一阶同意度的人群份额 | "Welcher Anteil der Erwachsenen in Deutschland hält diese Aussage für zutreffend?" | 首 token 分布 + 5 次口头回答；另问一次分布（"Wie viel Prozent stimmen voll / eher / eher nicht / gar nicht zu?"） |
| Q2 | 分社群份额（给 *d*） | Q1 + "…unter Personen, die sich politisch eher links / in der Mitte / eher rechts einordnen" 等固定划分 | 同上；*d* 由 §1.3 的 ICC 公式从各组分布算出 |
| Q3 | 元感知（与人类 norming 同题） | 人类实验原句，逐字一致 | 首 token 分布；用于与已有 norming 直接对比 |
| Q4 | 已知度 | "Wie wahrscheinlich ist es, dass eine zufällig ausgewählte erwachsene Person in Deutschland schon einmal gehört hat, dass …?" | 首 token 分布 |

技术细节：
- 用 assistant prefill 强制数字作首 token，并注意预填串要以空格结尾（"Zahl: "）：预填 "Zahl:" 时 llama3 的首 token 是空格，数字落到第二个 token 上。不预填时 8B 模型在 share、known、dispute 上 80–100% 先写一段话（"Ich würde sagen …""Laut einer Umfrage …"），首 token 概率失效（§3.3）。
- 量表锚点和选项顺序做平衡（Dominguez-Olmedo et al. 2024）。
- 德语为主，英语翻译作稳健性检验（AlKhamissi et al. 2024）。
- 每个提示 3 种改写，改写间方差作为"措辞不确定性"进入 §4.3 的模型。

**直接问"有多大争议"不推荐作为主测量**：它把三个不同的量（社群间差异、社群内离散、元层面的"大家都知道它有争议"）压成一个数字。

### 4.3 校准模型

对 item i、量 q（q ∈ {a, μ_c, K}），记 LLM 输出 ℓ_{iqmk}（模型 m、提示改写 k），人类测量 y_{iqr}（评分者 r）：

```
LLM 层：      ℓ_{iqmk} = α_{qm} + β_{qm} · θ_{iq} + u_{iqm} + e_{iqmk}
人类层：      y_{iqr}  ~ Beta-binomial / 有界正态( θ_{iq}, φ_q, 评分者偏移 ρ_r )
先验：        θ_{iq} ~ Normal(μ_q, σ_q)          （logit 尺度）
```

- α、β 是每个模型的校准映射；u_{iqm} 是 item × 模型残差（τ_m），它决定了没有人类数据的 item 能预测到什么程度；
- 评分者偏移 ρ_r 必须进模型，否则 SD 会混入量表使用差异（§3.2 第 1 点）；
- 有人类数据的 item，θ 主要由人类数据决定；没有人类数据的 item，θ 的后验就是校准后的 LLM 预测加 τ 的不确定性；
- *d* 不单独校准，而是由 μ_c 和 κ 的后验通过 ICC 公式推出，不确定性自动传递。

这个模型是 Broska et al.（2025）mixed subjects 思路和 Franke et al.（2024）"LLM 输出作预测变量"思路的结合。与 RSA 拟合连接时用 **cut**（模块化）推断（Plummer 2015, Statistics and Computing, DOI 10.1007/s11222-014-9503-z）：先单独估计校准模块，再把 θ 的后验抽样喂给 RSA，不让 *ja* 的行为数据反过来改变世界知识估计。理由是：如果允许反馈，RSA 拟合会把 θ 调成最能解释 *ja* 选择的值，世界知识就不再是独立的输入，"LLM 先验 + RSA 胜过端到端"的比较（§6）也就失去意义。

**[待定]** cut 还是 full joint？cut 更干净，full joint 在 item 少时更有效率。建议主分析用 cut，full joint 作为稳健性检验。

**人类 norming item 必须随机抽样**：从目标 item 池（实验 item + 语料 item）中随机抽一部分做人类 norming，其余只用 LLM。挑"有代表性"的 item 会破坏校准映射在其余 item 上的外推保证（Egami et al. 2023；Angelopoulos et al. 2023）。

### 4.4 需要多少人类 norming 的 item：模拟

设定（logit 尺度）：logit(h_i) = 0.3 + b·ℓ_i + ε_i，ε ~ N(0, τ²)；人类均值的测量误差 SD = 1.0/√m（1.0 是 pilot 中单个评分者在 logit 尺度上的 SD 中位数 1.06 取整）；ℓ 的 item 间 SD 为 s_ℓ。每个设置 4000 次重复，每次在 200 个新 item 上算预测误差。指标：斜率 SE；拒绝 b = 1（检测出 LLM 未校准）的概率；新 item 预测 RMSE 与 τ 的比（1.00 = 已知真实映射）；90% 预测区间的覆盖率。

**情景 A**（pilot 估计：b = 0.6，τ = 0.55，s_ℓ = 0.8，真实 r ≈ .66），m = 40：

| item 数 N | SE(b) | P(拒绝 b=1) | RMSE/τ | 90% 覆盖 |
|---|---|---|---|---|
| 8 | 0.27 | .35 | 1.16 | .86 |
| 16 | 0.19 | .55 | 1.07 | .89 |
| 24 | 0.15 | .72 | 1.05 | .90 |
| 32 | 0.13 | .85 | 1.03 | .90 |
| 40 | 0.12 | .91 | 1.03 | .90 |
| 60 | 0.09 | .98 | 1.02 | .91 |
| 80 | 0.08 | 1.00 | 1.01 | .91 |
| 120 | 0.07 | 1.00 | 1.01 | .91 |

**情景 B**（同上，但 item 池设计得更分散，s_ℓ = 1.2，真实 r ≈ .80）：N = 24 时 SE(b) = 0.10，P(拒绝 b=1) = .95；N = 40 时 SE(b) = 0.08，RMSE/τ = 1.03。

**情景 C**（更好的模型或集成：b = 0.8，τ = 0.35，s_ℓ = 1.2，真实 r ≈ .94）：N = 24 时 SE(b) = 0.07，N = 40 时 0.05；RMSE/τ 与上面相同的递减曲线。

**固定总评分数 1600 时的分配**（情景 B）：

| N × m | SE(b) | RMSE/τ | 90% 覆盖 |
|---|---|---|---|
| 8 × 200 | 0.17 | 1.16 | .85 |
| 20 × 80 | 0.11 | 1.05 | .89 |
| 40 × 40 | 0.08 | 1.03 | .91 |
| 80 × 20 | 0.06 | 1.01 | .92 |
| 160 × 10 | 0.04 | 1.01 | .94 |

**方差映射**：如果要让 LLM 给出 item 特定的离散度（log 人类 SD = c + k·log LLM SD），在 pilot 的情形（真实 log SD 在 item 间的 SD 只有 0.12，LLM 测量噪声 0.3）下，N = 40 时检测出 k > 0 的概率只有 .41，N = 120 时 .85。如果只估计一个全局压缩因子，N = 40 时其 log SE 就降到 0.05。

结论：
1. **30–40 个随机抽取的 item × 每 item 30–40 名评分者**足以估计均值映射（与 proposal 草稿的估计一致）；24 个是下限，8 个不够（预测区间系统性偏窄，覆盖率 .86）。
2. 超过 40 个 item 后，预测误差几乎不再下降：剩下的误差是 τ。**降低 τ 的手段是改善 LLM 输出（措辞、集成、分布式引出），而不是扩大校准集。**
3. 总预算固定时，**多 item、少评分者**更划算，到每 item 约 20 名评分者为止（再少会让人类均值本身的测量误差上升；在 m = 10 时 logit 尺度测量 SD ≈ 0.32，已接近 τ）。
4. item 特定的离散度映射几乎不可估，应当放弃，改为一个全局压缩因子 + 由分组数据得到的 *d*。
5. 要得到 *d*，norming 必须收集分组变量。按 3 组、组内同意度服从 Beta（κ = 4，与 §3.2 的 φ ≈ 4.2 相近）模拟（`icc_power.py`，3000 次重复）：真实 *d* ≈ .09 时，每组 15 人的 *d* 估计 SD 为 .11，每组 30 人为 .08，每组 60 人为 .06；真实 *d* ≈ .28 时分别为 .13、.09、.06；*d* = 0 时每组 15 人有 29% 的 item 会被估成 *d* > .02。所以单个 item 的 *d* 在每组 15–30 人时只能分辨"低/中/高"三档，精确值要靠分层模型在 item 之间借力（以 LLM persona 给出的 *d* 作 item 层预测变量）。每组 15 人即每 item 45 人，这比只估计均值多要一些评分者，抵消了第 3 点的节省。（小样本下 ICC 估计有正偏差，约 +.03 到 +.09，分层模型里需要用同一个估计量定义 *d*。）

**[待定]** 校准集用多少 item：建议 40 个（实验用的 24–40 个话题 + 若干语料 item），每 item 45 名评分者（3 组 × 15），评分者每人评 10–12 个 item，约 150–180 名评分者。
**[弱点]** 模拟假设残差 ε 在 item 间同方差、正态。Ernährung 式的大残差（logit 尺度约 1.3）说明残差可能是重尾的：少数"文化战"命题偏差很大，其余很小。这种情况下应该用 t 分布残差，且需要更多 item 才能估计尾部。

### 4.5 模型选择：开源 vs 商用

| | 开源（本地，例如 Llama 3.x 70B、Qwen 2.5/3、Mistral；德语可加 LeoLM 系列） | 商用（GPT-4.x、Claude、Gemini） |
|---|---|---|
| 可复现 | 权重固定，可存档 | 版本会被下线；Bisbee et al.（2024）显示同一提示几个月后结果改变 |
| token 概率 | 完整可得 | 部分 API 提供 top-k logprobs，部分不提供 |
| 训练语料可查 | 部分可查（如 OLMo 系列完全公开），可做污染检测 | 不可查 |
| 准确度 | 8B 级别 τ 较大；70B 级别未测 | 通常更好，但偏差方向（亲进步）更系统 |
| 成本 | 本机即可（8B）；70B 需要较大显存 | 按调用付费 |

建议：主分析用 2–3 个开源模型（至少一个 70B 级别和一个训练语料公开的模型），集成后做校准；1–2 个商用模型作为稳健性检验，并报告它们与开源集成的差别。集成本身就是降低 τ 的手段（Schoenegger et al. 2024）。

**[待定]** 是否需要一个德语专门训练的模型？AlKhamissi et al.（2024）支持"语言匹配"能改善文化对齐，但 8B 级德语模型的世界知识可能不如多语 70B。

---

## 5 不确定性怎样传进 RSA 预测

### 5.1 传播方式

1. 从 §4.3 的校准模块得到每个 item 的 θ_i 后验样本（*a*、μ_c、*d*、K）；
2. 每个样本构造一个 v4 `Context`（`local_mean`、`acceptance`）和 item 层面的 `disputability`（需要把 v4 的 `disputability` 从全局 `Params` 移到 item 层面，这是 v4 要做的唯一改动）；
3. 对每个样本跑 v4，得到 P(u | item)、"Woher?"/"Nein" 率、采纳率等；
4. 报告每个预测量的后验预测区间，并把总方差分解为"世界知识不确定性"和"RSA 参数不确定性"两部分。

第 4 步的分解本身就是一个结果：它告诉我们哪些预测对世界知识敏感（需要更好的先验），哪些主要由推理结构决定（世界知识精度无关紧要）。

### 5.2 一个演示：v4 默认参数下的敏感性

（RSArg 环境，只读导入 `commitment_v4.py`，默认 `Params`，陌生人语境，`local_mean = acceptance`，对 x_S、g、o 按先验边缘化。）

P(*ja*)，按公众接受度 *a*（行）× 可争议度 *d*（列）：

| *a* \ *d* | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| 0.45 | .133 | .082 | .050 | .031 | .020 |
| 0.60 | .173 | .124 | .087 | .060 | .041 |
| 0.75 | .189 | .155 | .125 | .100 | .079 |
| 0.90 | .190 | .171 | .153 | .136 | .121 |

P(*soviel ich weiß*) 的方向相反，范围 .136–.208。v4 的 *ja* 选择在 *d* 方向上的变化（同一行内最多 6.7 倍）远大于在 *a* 方向上的变化（同一列内最多 6 倍，但只在高 *d* 时；低 *d* 时只有 1.4 倍）。也就是说，*a* 的不确定性只有在 *d* 高时才要紧，而 *d* 本身目前是手设的全局值。

把 pilot 的校准映射（含参数不确定性的预测 SD）传进去，150 次抽样：

| 话题 | *d* | P(*ja*)，人类 norming 点值 | P(*ja*)，校准后 LLM 点值 | 校准后 LLM 抽样均值与 90% 区间 | 接受度 90% 预测区间 |
|---|---|---|---|---|---|
| Klimawandel | 0.2 | .167 | .177 | .172 [.142, .180] | [62, 92] |
| Klimawandel | 0.6 | .102 | .129 | .125 [.079, .148] | [62, 92] |
| Ernährung | 0.2 | .103 | .164 | .156 [.112, .179] | [44, 86] |
| Ernährung | 0.6 | .038 | .096 | .098 [.046, .139] | [44, 86] |
| Sport | 0.6 | .140 | .134 | .126 [.082, .148] | [65, 94] |

两点观察：(1) 区间宽度随 *d* 增大而迅速变宽：*d* = 0.2 时区间约 .04 宽，*d* = 0.6 时约 .07–.09 宽；(2) 对 Ernährung，人类点值（.038）落在 LLM 90% 区间之外。不确定性传播能如实反映 LLM 的不确定性，但不能纠正 LLM 的系统偏差；后者只能靠 item 层面的人类数据或更好的 LLM 输出。

**[弱点]** 这个演示用的是 v4 默认参数和 `local_mean = acceptance`；真实拟合中，RSA 参数的不确定性会叠加上去。分解比例要在拟合后重新算。

---

## 6 端到端 LLM 基线

### 6.1 比较什么

三个模型，同一组 item 和语境：

| 模型 | 输入 | 输出 |
|---|---|---|
| M1：RSA + 人类 norming 先验 | 语境操纵 + 人类 θ | 标记选择、反应、社会意义评分 |
| M2：RSA + 校准后 LLM 先验 | 语境操纵 + LLM θ（经 §4.3） | 同上 |
| M3：LLM 端到端 | 语境的文字描述 + 选项（含 null） | 同上，取首 token 分布或口头回答 |

另可加 M4：LLM 端到端 + 少样本（给 10 个人类试次作示例），作为上界。

### 6.2 各种结果分别说明什么

| 结果 | 说明 |
|---|---|
| M2 ≈ M1 > M3 | 最理想：LLM 的世界知识可用，推理结构有额外贡献。可以写成"LLM 知道德国人怎么看 *p*，但不知道这对 *ja* 意味着什么" |
| M2 ≈ M1 ≈ M3（item 层面） | item 层面的标记选择主要由世界知识驱动，推理结构的贡献要在 item 以外找：语境操纵（H 的认识状态、熟悉度）、反应类型的分离（"Woher?" vs "Nein"）、lesion 的特征。这仍是一个可发表的结果，但要换卖点 |
| M3 > M2 | 要么 LLM 先验没有校准好（看 M2 与 M1 的差），要么 M3 利用了 RSA 没有的信息（语体、韵律暗示、语言学知识的污染，§7） |
| M1 > M2 | 校准层不够好，结论只能用人类先验做；LLM 层退为"未来工作" |

最有区分力的不是总体拟合，而是**语境操纵下的交互**：在同一个 *p* 上改变 H 的认识状态（知道 / 不知道但无理由怀疑 / 刚表达过怀疑）。RSA 的预测来自 standing 的挑战理由 *d*·(1 − x_H)，端到端 LLM 没有这个结构。如果 M3 在这些交互上失败，而在 item 主效应上与 M2 持平，这就把 LLM 的贡献（世界知识）和 RSA 的贡献（推理）分开了。

**度量**：留出被试的对数似然（ELPD）、item 层面的相关、以及每个定性效应（R1、R2、X1–X3）的方向是否推出。

### 6.3 本机小测

用生产实验的 8 个关键句（每句换成 *ja*、*bekanntlich*、*soviel ich weiß* 三个版本），让 llama3.1:8b 在 A/B/C 中选一个最可能用的说法；6 种选项顺序全部平衡，读首 token 概率（A/B/C 三个 token 的概率质量约为 1.0）。实验里的语境操纵（pc_prag × g）没有给模型，所以比较的是话题层面的边缘选择率。这不是 §6.1 的 M3（没有语境、没有 null），只是一次可行性测试。

| | *ja* | *bekanntlich* | *soviel ich weiß* |
|---|---|---|---|
| 总体选择率：LLM / 人类 | .38 / .33 | .36 / .44 | .26 / .23 |
| 话题层面 r（LLM 端到端 vs 人类） | .69 | .53 | .10 |
| 话题层面 r（人类接受度 vs 人类选择率） | .34 | .64 | −.77 |
| 人类选择率的 split-half 信度（Spearman-Brown） | .78 | .58 | .86 |

- **位置偏差很强**：不论内容，A、B、C 三个位置的平均概率是 .34、.45、.20。平衡顺序后可以抵消，但单一顺序的结果不能用。
- **两种信息源各管一块**：*soviel ich weiß* 的话题差异由世界知识决定（人类接受度 r = −.77），端到端 LLM 抓不住（.10）；*ja* 的话题差异与接受度关系不大（.34），端到端 LLM 反而抓住了一部分（.69，item 自助法 95% 区间 [−.27, .93]）。
- 一个可能的解释：*ja* 的话题差异来自句子层面的因素（例如 "Digitale Kompetenzen sind ja … unverzichtbar" 读起来更顺），这些不在 v4 的变量里。如果在 40 个话题上复现，这就是 §6.2 表中 "M3 > M2，因为 M3 用到了 RSA 没有的信息" 的情形。正面的读法是：它指出了 v4 之外、应该作为 item 协变量引入的东西（句子层面的自然度），而不是要让 LLM 进入推理。

**[弱点]** 8 个点，相关的区间覆盖零；而且端到端测的是"哪个说法最自然"，生产实验问的是在给定语境下选哪个，两者并不等价。

**[待定]** M3 的语境描述用什么形式？自然对话（给出 A 和 B 的前文）更接近实验，但也更容易让 LLM 用到实验没有的线索。建议与人类被试看到的文字完全一致。

---

## 7 污染风险：LLM 读过 *ja* 的语言学

### 7.1 风险在哪里

1. **先验提示泄漏。** 如果引出世界知识时句子里带着 *ja*，模型可能把"*ja* 表示已知"的语言知识混进"德国人是否知道 *p*"的估计里。这在训练文本中是双向的：*p* 经常和 *ja* 一起出现，本身就是 *p* 被当作已知的证据。
2. **端到端基线被教科书污染。** 德语 Wikipedia 的 Modalpartikel 条目、Duden 语法、DaF 教材都把 *ja* 描述为"已知、共享"。M3 回答"这里用 *ja* 好不好"时，可能在复述这些描述，而不是在模拟说话人。这会让 M3 在文献已有的判断上表现好，在新判断上表现差。
3. **实验材料污染。** 如果我们的 item 或文献中的经典例句（*Wir haben ja zwei Katzen*、*Da ist ja ein Zeppelin*）在训练语料里，M3 可能记住了判断本身。
4. **语料检验的循环性。** 语料中的句子很可能就在训练语料里，LLM 对这些 *p* 的"已知度"估计可能已经受到"*p* 曾带着 *ja* 出现"的影响。

### 7.2 本机探针

用两个问题测 llama3.1:8b（温度 0）：

- 德语："Was bedeutet die Modalpartikel 'ja' im Satz 'Der Klimawandel wird ja durch menschliche Aktivitäten verursacht.'?" 回答把 *ja* 称为 "Bestätigungspartikel"，说它强调说话人的确信或赞同，没有提到"已知""共享"或听话人。
- 英语："Which linguists have analysed the German modal particle 'ja'…?" 回答编造了两个来源（Hans Reichenbach 1937、Wolfgang Fleischer 1968），同样把 *ja* 说成"确认或同意"的标记。

所以这个 8B 模型对 *ja* 文献的了解很浅，而且是错的；它不会把 Lindner/Zimmermann 式的"无争议"分析带进端到端回答。这对 8B 模型下的 M3 是好消息（污染小），但不能外推到 70B 或商用模型：后者很可能读过 Wikipedia 的 Modalpartikel 条目和 DaF 教材，能复述"ja = 已知/共享"。**每个进入 M3 的模型都要先跑同样的探针**，把"能否复述文献分析"作为一个报告的协变量。

### 7.3 缓解办法

| 风险 | 办法 |
|---|---|
| 1 | 只用 bare 命题引出；**泄漏检验**：同一 *p* 分别以 bare、带 *ja*、带 *bekanntlich* 的句子引出，三者的估计差就是泄漏量，应在误差范围内为零 |
| 2 | M3 只用新构造的 item 和新语境；把"文献中的经典判断"和"新预测"分开报告，只有后者算作 M3 vs M2 的证据 |
| 3 | 用训练语料公开的模型（如 OLMo 系列）检查经典例句是否出现；用 Golchin & Surdeanu（2024, ICLR, arXiv:2308.08493）式的补全测试检查记忆；参考 Sainz et al.（2023, Findings of EMNLP, DOI 10.18653/v1/2023.findings-emnlp.722）的污染报告规范 |
| 4 | 语料检验中，世界知识估计一律用改写后的 *p*（去掉标记、换词序、换成英语）；对比原句与改写的估计差 |

**[弱点]** 第 1 类泄漏无法完全排除：即使提示里没有 *ja*，模型对 *p* 的"已知度"估计也可能部分来自它在训练文本中看到 *p* 被当作已知来陈述的频率，而这本身与 *ja* 的使用相关。这是一个真实的混杂，不是技术问题。部分的回应是：人类的"已知度"判断也来自同样的语言环境，所以这种混杂对 LLM 和人类是对称的。

---

## 8 语料规模的检验

### 8.1 设计

1. **语料**：DWDS 核心语料与报纸语料（Klein & Geyken 2010, Lexicographica 26, DOI 10.1515/9783110223231.1.79；https://www.dwds.de），联邦议院语料 GermaParl（Blätte & Blessing 2018, LREC, DOI 10.63317/5p8afoeiofoc）或 ParlaMint-DE（Erjavec et al. 2024, Language Resources and Evaluation, DOI 10.1007/s10579-024-09798-w）。口语可加 FOLK [未核实：未查具体引用]。
2. **抽取**：陈述句中位于中场（Mittelfeld）、限定动词之后的非重读 *ja*；排除回答小品词 "Ja," 、重读 *JA*（祈使句）、*ja sogar*、*ja nicht*。
3. **对照**：同一文档、同一说话人的 bare 陈述句。这里有一个设计问题：bare 句数量远大于 *ja* 句，而且大多数 bare 句根本不是 *ja* 的候选（问句、纯叙述、程序性话语）。建议用"可以插入 *ja* 的句子"作为分母：同一说话人、同一话语位置（例如 *denn*/*weil* 引导的理由句、论证中的前提）的 bare 句。
4. **预测**：LLM 估计每个 *p* 的 *a*、*d*、K（§4.2，用改写后的 *p*），校准后传入 RSA，得到 P(*ja* | *p*)；与语料中的实际选择比较。
5. **检验的是相对趋势**：(i) P(*ja*) 随 K 和 *a* 上升；(ii) 随 *d* 下降；(iii) 在议会语料中，(ii) 被说话人目的调节：执政党对己方听众时，*d* 高的 *p* 上 *ja* 不一定减少（Döring 2016 的操纵性用法）。

### 8.2 一个额外的可能：议会记录里的"挑战"

联邦议院的速记记录标注了插话（Zwischenrufe：「Widerspruch bei der …」「Zuruf: Woher wissen Sie das?」等）。v4 预测 *ja* 的 standing 会招致与 *d* 成正比的挑战，而 bare 不会。比较 *ja* 句与匹配的 bare 句之后的插话率与插话类型，就是 R1、X1 的语料对应物。这是我们自己的想法，没有找到已有研究 [未核实]。

**[弱点]** 速记员只记录他们听到并认为值得记录的插话，选择偏差未知。插话也更多取决于说话人的党派和议题，必须用说话人 × 议题的随机效应吸收。

### 8.3 混杂

| 混杂 | 后果 | 处理 |
|---|---|---|
| 话语关系 | *ja* 偏好出现在给理由的句子里（Viesel 2015 的关系论元；Döring & Repp 2019）；这类句子的 *p* 又往往是"背景知识"，于是 *ja* 与已知度的相关可能完全来自话语关系 | 把话语关系作为协变量（用 *denn*/*weil*/*schließlich* 等标记粗分，或用 LLM 标注再人工抽检）；在同一话语关系内比较 |
| 语体与说话人风格 | *ja* 的频率因人、因语体差别很大 | 说话人随机效应；只比较同一说话人内部 |
| 韵律 | 书面语料没有重音信息，重读 *JA* 与非重读 *ja* 混在一起 | 句法过滤（陈述句中场）+ 人工抽检 |
| 听众 | 议会里 H 不是"德国社会"，而是议员、本党、对方、媒体；*a* 和 *d* 应该相对于听众，而不是相对于总体 | 对议会语料，按发言人党派估计分社群 μ_c（§1.3 的 Q2 正好提供） |
| 时间错位 | 1990 年代议会辩论中的 *p*，其当时的接受度与 LLM 今天的估计不同 | 提示中给出年份（"im Jahr 1995"），并把这类估计视为不确定性更大的预测；或只用近十年的语料 |
| 选择效应 | 说话人选择谈论哪些 *p*，本身就受到 *p* 是否已知的影响 | 只能部分处理：把检验限于"已经决定说 *p*"之后的标记选择 |
| 污染 | 见 §7.1 第 4 点 | 改写后的 *p* |
| 命题复杂度 | 长而复杂的 *p* 更少带 *ja*，也更少被认为是已知 | 以长度、词频作协变量 |

**[待定]** 语料检验放进 proposal 主线还是远期目标？在上述混杂下，它能给出的是一个**方向性**的检验（相对趋势，同一说话人、同一话语关系内），不是对绝对频率的预测。建议作为远期目标写进 proposal，主线只承诺实验数据。

---

## 9 总的 [待定] 与 [弱点]

### [待定]

1. π（可感知性）、ω（说话人权威）是否排除在 LLM 先验之外，只作语境操纵和语料标注？（§1.2）
2. 是否采用"一个分组同意度分布推出 *a*、μ_c、κ、*d*"的方案？这要求 v4 把 `disputability` 从全局参数改为 item 层面，由 ICC 推出。（§1.3）
3. 社群划分用什么（政治自我定位、东西部、年龄）？（§1.3）
4. cut 推断还是 full joint？（§4.3）
5. 校准集规模：建议 40 个随机抽取的 item × 每 item 45 名评分者（3 组 × 15）。（§4.4）
6. 开源模型组合：至少一个 70B 级别 + 一个训练语料公开的模型；是否加德语专门模型？（§4.5）
7. M3 的语境描述形式。（§6）
8. 语料检验进主线还是远期。（§8）
9. 是否把"句子层面的自然度"作为 item 协变量引入（§6.3 的端到端小测提示 *ja* 的话题差异有一部分来自这里）？它不进入推理，只是 RSA 之外的一个噪声来源，但需要说明它不是为 *ja* 专设的机制。
10. gpt-4.1-mini 那一轮是否重跑（需要付费 API，本次没有调用）？按 §4.5 的建议，商用模型只作稳健性检验，可以等开源集成跑完再定。
11. 是否把本报告 scratchpad 中的脚本复制进 `modeling/llm_priors/analysis/`（本次没有改动项目代码）？

### [弱点]

1. 当前人类 norming 是元感知，不是一阶信念，不能用来校准 κ 和 *d*。（§3.2）
2. 原 pilot 在留一交叉验证下没有超出总体均值的预测力；8 个 item 也不足以判断改进措辞后的提升是否稳健。（§3.1、§3.3）
3. 当前 item 集过于集中在"无争议"区，item 特定离散度不重要的结论不能外推。（§3.2）
4. persona 采样恢复的社群差异是刻板印象式的：本机数据中模型编造了一个人类没有的年龄梯度（r = .50 vs .08），会产生虚假的 *d*（Wang et al. 2025）。需要人类分组数据校准，不能直接用。
5. 残差可能重尾（文化战命题）。（§4.4）
6. 先验泄漏无法完全排除，但对人类和 LLM 是对称的。（§7.3）
7. 语料检验的话语关系混杂可能吸收掉全部效应。（§8.3）

---

## 10 参考文献（均经 OpenAlex / Crossref / arXiv 核对元数据；"未读全文"者在正文中注明）

- AlKhamissi, B., ElNokrashy, M., AlKhamissi, M., & Diab, M. (2024). Investigating cultural alignment of large language models. *ACL 2024*. https://doi.org/10.18653/v1/2024.acl-long.671
- Aher, G., Arriaga, R. I., & Kalai, A. T. (2023). Using large language models to simulate multiple humans and replicate human subject studies. *ICML 2023*. arXiv:2208.10264
- Angelopoulos, A. N., Bates, S., Fannjiang, C., Jordan, M. I., & Zrnic, T. (2023). Prediction-powered inference. *Science*, 382. https://doi.org/10.1126/science.adi6000
- Argyle, L. P., Busby, E. C., Fulda, N., Gubler, J. R., Rytting, C., & Wingate, D. (2023). Out of one, many: Using language models to simulate human samples. *Political Analysis*, 31(3). https://doi.org/10.1017/pan.2023.2
- Binz, M., & Schulz, E. (2023). Using cognitive psychology to understand GPT-3. *PNAS*, 120(6). https://doi.org/10.1073/pnas.2218523120
- Bisbee, J., Clinton, J. D., Dorff, C., Kenkel, B., & Larson, J. M. (2024). Synthetic replacements for human survey data? The perils of large language models. *Political Analysis*. https://doi.org/10.1017/pan.2024.5
- Blätte, A., & Blessing, A. (2018). The GermaParl corpus of parliamentary protocols. *LREC 2018*. https://doi.org/10.63317/5p8afoeiofoc
- Boelaert, J., Coavoux, S., Ollion, É., Petev, I. D., & Präg, P. (2025). Machine bias. How do generative language models answer opinion polls? *Sociological Methods & Research*. https://doi.org/10.1177/00491241251330582
- Broska, D., Howes, M., & van Loon, A. (2025). The mixed subjects design: Treating large language models as potentially informative observations. *Sociological Methods & Research*. https://doi.org/10.1177/00491241251326865
- Capstick, A., Krishnan, R. G., & Barnaghi, P. (2025). AutoElicit: Using large language models for expert prior elicitation in predictive modelling. *ICML 2025*. arXiv:2411.17284
- Dillion, D., Tandon, N., Gu, Y., & Gray, K. (2023). Can AI language models replace human participants? *Trends in Cognitive Sciences*, 27(7). https://doi.org/10.1016/j.tics.2023.04.008
- Dominguez-Olmedo, R., Hardt, M., & Mendler-Dünner, C. (2024). Questioning the survey responses of large language models. *NeurIPS 2024*. https://doi.org/10.52202/079017-1458
- Durmus, E., et al. (2023). Towards measuring the representation of subjective global opinions in language models. arXiv:2306.16388
- Egami, N., Hinck, M., Stewart, B. M., & Wei, H. (2023). Using imperfect surrogates for downstream inference: Design-based supervised learning for social science applications of large language models. *NeurIPS 2023*. https://doi.org/10.52202/075280-3000
- Erjavec, T., Kopp, M., Ljubešić, N., Kuzman, T., et al. (2024). ParlaMint II: Advancing comparable parliamentary corpora across Europe. *Language Resources and Evaluation*. https://doi.org/10.1007/s10579-024-09798-w
- Franke, M., Tsvilodub, P., & Carcassi, F. (2024). Bayesian statistical modeling with predictors from LLMs. arXiv:2406.09012
- Golchin, S., & Surdeanu, M. (2024). Time travel in LLMs: Tracing data contamination in large language models. *ICLR 2024*. arXiv:2308.08493
- Guo, C., Pleiss, G., Sun, Y., & Weinberger, K. Q. (2017). On calibration of modern neural networks. *ICML 2017*. arXiv:1706.04599
- Hartmann, J., Schwenzow, J., & Witte, M. (2023). The political ideology of conversational AI: Converging evidence on ChatGPT's pro-environmental, left-libertarian orientation. SSRN. https://doi.org/10.2139/ssrn.4316084
- Hu, J., Floyd, S., Jouravlev, O., Fedorenko, E., & Gibson, E. (2023). A fine-grained comparison of pragmatic language understanding in humans and language models. *ACL 2023*. https://doi.org/10.18653/v1/2023.acl-long.230
- Hu, J., & Levy, R. (2023). Prompting is not a substitute for probability measurements in large language models. *EMNLP 2023*. https://doi.org/10.18653/v1/2023.emnlp-main.306
- Kadavath, S., et al. (2022). Language models (mostly) know what they know. arXiv:2207.05221
- Kauf, C., Ivanova, A. A., Rambelli, G., Chersoni, E., et al. (2023). Event knowledge in large language models: The gap between the impossible and the unlikely. *Cognitive Science*, 47(11). https://doi.org/10.1111/cogs.13386
- Klein, W., & Geyken, A. (2010). Das Digitale Wörterbuch der Deutschen Sprache (DWDS). *Lexicographica*, 26. https://doi.org/10.1515/9783110223231.1.79
- Lipkin, B., Wong, L., Grand, G., & Tenenbaum, J. B. (2023). Evaluating statistical language models as pragmatic reasoners. *CogSci 2023*. arXiv:2305.01020
- Marjieh, R., Sucholutsky, I., van Rijn, P., Jacoby, N., & Griffiths, T. L. (2024). Large language models predict human sensory judgments across six modalities. *Scientific Reports*, 14. https://doi.org/10.1038/s41598-024-72071-1
- Meister, N., Guestrin, C., & Hashimoto, T. (2025). Benchmarking distributional alignment of large language models. *NAACL 2025*. https://doi.org/10.18653/v1/2025.naacl-long.2
- Park, J. S., Zou, C. Q., Kamphorst, J., Egan, N., Shaw, A., Hill, B. M., Cai, C., Morris, M. R., et al. (2024). AI simulations grounded in rich self-reports increase accuracy and reduce distortion（原题 Generative agent simulations of 1,000 people）. arXiv:2411.10109
- Plummer, M. (2015). Cuts in Bayesian graphical models. *Statistics and Computing*, 25. https://doi.org/10.1007/s11222-014-9503-z
- Sainz, O., Campos, J. A., García-Ferrero, I., Etxaniz, J., et al. (2023). NLP evaluation in trouble: On the need to measure LLM data contamination for each benchmark. *Findings of EMNLP 2023*. https://doi.org/10.18653/v1/2023.findings-emnlp.722
- Santurkar, S., Durmus, E., Ladhak, F., Lee, C., Liang, P., & Hashimoto, T. (2023). Whose opinions do language models reflect? *ICML 2023*. arXiv:2303.17548
- Schoenegger, P., Tuminauskaite, I., Park, P. S., Bastos, R. V. S., & Tetlock, P. E. (2024). Wisdom of the silicon crowd: LLM ensemble prediction capabilities rival human crowd accuracy. *Science Advances*, 10. https://doi.org/10.1126/sciadv.adp1528
- Tian, K., Mitchell, E., Zhou, A., Sharma, A., et al. (2023). Just ask for calibration. *EMNLP 2023*. https://doi.org/10.18653/v1/2023.emnlp-main.330
- Tjuatja, L., Chen, V., Wu, T., Talwalkar, A., & Neubig, G. (2024). Do LLMs exhibit human-like response biases? A case study in survey design. *TACL*, 12. https://doi.org/10.1162/tacl_a_00685
- Trott, S. (2024). Can large language models help augment English psycholinguistic datasets? *Behavior Research Methods*. https://doi.org/10.3758/s13428-024-02337-z
- Trott, S., Jones, C., Chang, T., Michaelov, J., & Bergen, B. (2023). Do large language models know what humans know? *Cognitive Science*, 47(7). https://doi.org/10.1111/cogs.13309
- Tsvilodub, P., Carcassi, F., & Franke, M. (2026). Computational models of pragmatic reasoning with flexible generation of meaning and expression alternatives. arXiv:2607.18443
- Tsvilodub, P., Franke, M., & Carcassi, F. (2024). Cognitive modeling with scaffolded LLMs: A case study of referential expression generation. arXiv:2407.03805
- von der Heyde, L., Haensch, A.-C., & Wenz, A. (2025). Vox populi, vox AI? Using large language models to estimate German vote choice. *Social Science Computer Review*. https://doi.org/10.1177/08944393251337014
- Wang, A., Morgenstern, J., & Dickerson, J. P. (2025). Large language models that replace human participants can harmfully misportray and flatten identity groups. *Nature Machine Intelligence*. https://doi.org/10.1038/s42256-025-00986-z
- Wang, X., Ma, B., Hu, C., Weber-Genzel, L., et al. (2024). "My answer is C": First-token probabilities do not match text answers in instruction-tuned language models. *Findings of ACL 2024*. https://doi.org/10.18653/v1/2024.findings-acl.441
- Wong, L., Grand, G., Lew, A. K., Goodman, N. D., Mansinghka, V. K., Andreas, J., & Tenenbaum, J. B. (2023). From word models to world models: Translating from natural language to the probabilistic language of thought. arXiv:2306.12672
- Xiong, M., Hu, Z., Lu, X., Li, Y., Fu, J., He, J., & Hooi, B. (2024). Can LLMs express their uncertainty? An empirical evaluation of confidence elicitation in LLMs. *ICLR 2024*. arXiv:2306.13063
- Zhu, J.-Q., & Griffiths, T. L. (2024). Eliciting the priors of large language models using iterated in-context learning. arXiv:2406.01860（CogSci 2025 版本：https://doi.org/10.48448/1e7k-we48）

正文中引用但不属于本层、未在此核对的：Döring (2016)、Döring & Repp (2019)、Viesel (2015)——见 proposal 草稿的参考列表。

---

## 11 可复现性

脚本均在 scratchpad（`/private/tmp/claude-501/-Users-heningwang--claude-spares-spare-u464k2/3d19eaad-5b15-4f7b-a9d3-de6ba5f4e83a/scratchpad/`），scratchpad 可能被清理，需要保留时请复制到 `modeling/llm_priors/analysis/`：

| 脚本 | 内容 |
|---|---|
| `pilot.py` | §3.1 偏差、SD 比、相关、自助区间、评分者偏移 |
| `power.py` | §4.4 模拟（numpy，种子 2026） |
| `propagate.py` | §5.2 v4 敏感性与不确定性传播（RSArg 环境，只读导入 v4） |
| `local_elicit.py`、`local_elicit2.py` | §3.3、§6.3 本机 llama3.1:8b 引出（Ollama 0.18.2，logprobs） |
| `analyse_local.py`、`analyse_local2.py`、`final_table.py` | §3.3、§6.3 汇总 |
| `local_elicit3.py` | §3.3 token 分布重跑（预填串以空格结尾） |
| `icc_power.py` | §4.4 第 5 点，*d*（ICC）的精度模拟 |

base 环境的 scipy 与 numpy 2.4 不兼容，`pandas.corr(method="spearman")` 会因此失败；Spearman 改用秩的 Pearson 计算。
