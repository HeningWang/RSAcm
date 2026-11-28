# 汇总：三层调研合成一个研究计划

状态：汇总阶段，2026-11-27。输入是三份独立报告和各自的对抗式核查：`A_puzzles.md` + `A_puzzles_verification.md`，`B_theory.md` + `B_theory_verification.md`，`C_llm.md` + `C_llm_verification.md`；另读了 `proposal_draft.md`、`../CogSci2027/ja_puzzles.html`、`../CogSci2027/outline_v4.md`、`modeling/mentalist_cg/commitment_v4.py`、`phenomena_v4.py`、`results/ablation_v4.csv`。本文件没有新跑模拟，所有数字都来自上述报告，且只采用核查后保留的版本。

处理规则（类比证明里组装引理）：
- 核查判为**成立**的结论直接用；
- 判为**削弱**的结论只带限定语使用，限定语写在同一句里；
- 判为**驳倒**或**部分驳倒**的部分删去，列在 §2.4，不再出现在后文；
- 核查指出的错误引用一律改正，不再沿用原报告的写法。

标记：**[待定]** 要作者拍板；**[弱点]** 最容易被问倒；**[未核实]** 本次和此前各轮都没能确认；**[我们的推导]** 原作者没有这样说。

---

## 1 研究计划（一段话）

我们想说明，德语 *ja*、*bekanntlich*、*soviel ich weiß* 的分布、拒绝方式和社会意义，可以由一个承诺式 RSA 模型推出：每个 marker 只在词汇上多承诺一个 standing 对象，并带一个"H 凭自己的证据有多大理由挑战它"的函数（warrant），其余的产出、反应、采纳和社会意义都由同一套说话人与听话人推理得出。各家 *ja* 分析在这个模型族里是 warrant 函数的不同取法（T0–T5 只差 warrant；Krifka 式承诺、Viesel 的关系论元和 use-conditional 读法还要改 CG 规则或反应集），所以理论之争可以转成"在哪一格测什么反应"。warrant 的输入有一部分是世界知识（*p* 在社群间有多大分歧，H 多半是否已经知道 *p*）。这些量先由人类 norming 测，再由经过校准的 LLM 推广到更多 item；LLM 只提供 item 层面的群体量，推理留在 RSA 里。计划按"模拟上的 proof of concept → norming 与 LLM 校准 → 实验 → 嵌套模型比较"四步推进，拟合优度排在模型的一般性之后。

---

## 2 每层核查后留下的核心

### 2.1 路线 A（puzzle → 最少成分）

| # | 保留的结论 | 核查判定与限定 | 依据 |
|---|---|---|---|
| A-1 | v4 里 *ja* 没有正面的语用价值：*ja* 的产出概率超过 bare 时，全部满足 cost_ja < cost_bare（seed 1、0、2、42 下分别为 20、19、18、15 组，均无例外）；令两者成本相等后，100 组里 *ja* 一次也没胜出 | **成立**。限定：关掉 accountability 且成本相等时 *ja* .2236 > bare .2234，正值极小，所以"永远没有"要改成"几乎没有"；原报告的 .159/.278 出自 local_mean = .6，不是 .85 | v4 探针；K&K 2012 §2.2.1 的冗余观察 |
| A-2 | R2（"undisputable new *p* 被接受"）测的是 H 的接受率，不是 *ja* 的适切或产出；它在 no_standing 和 box 下都是 .90，比完整模型的 .75 还高，所以 R2 不诊断 standing | **削弱后保留**。原报告"v4 用低 *d* 推出 Viesel 的 Cedrick 例"要改为"v4 的 R2 只测接受率，bare 同样满足"。R2 的出处标签"Viesel 2015"应改为我们的预测 | `ablation_v4.csv`；Viesel 2015 (3) |
| A-3 | Cedrick 例（Viesel 2015 (3)，OK）与"年轻父亲对路人"（Zimmermann 2011 (8a)，#）在 v4 里落在相近的格：*d* = .05 时 *ja* .215、bare .273 | **削弱**。两例不只差"*p* 是否回答 QUD"：熟悉度不同（熟人 vs 路人），(8a) 前面没有问题，Zimmermann 把 (8a) 归为 breaking news。Cedrick 例的 *p* 是第三人的事 | Viesel 2015 [原文]；Zimmermann 2011 [原文] |
| A-4 | QUD/激活（Q）是 P1、P2、P3、P5 共同指向的缺失成分 | **削弱**。不是"唯一需要新增的成分"：P2、P3 还要 *doch* 进入备选集（K，新词条）；P5 还要改效用（QUD 相对的信息效用，或把 E3 的读数放进效用），以及 v4 里不存在的反预设推理。以上都还没实现、没模拟 | Rojas-Esponda 2014（*doch* 重新回答已关闭的 QUD）[核实] |
| A-5 | 文献里的 # 可以部分解释为备选竞争（有 *doch* 时 *ja* 的 S1 概率被压低） | **削弱**，标 [我们的推导]。Döring (43) 本人的解释是 A 的问题表明 A 不知道，加上 *ja* 的 factive 成分，不是竞争；同页 (42)、(44) 里 *ja* 和 *doch* 都 #，是反例。softmax 只有在 α 高或效用差大时才"接近零" | Döring 2016 (42)–(44)；Schlenker 2012 宜写成"部分归约为 Gricean 推理" |
| A-6 | R1、R4、A3 在完整模型里 1.00，在 no_standing 和 box 下 0.00 | **削弱为定义性后果**。no_standing 把 challenge_standing 的效用设为 −∞，A3 只是对 `common_ground` 的集合检查。这组 100/0 不能叫"最干净的证据"，只能叫"standing 的定义性后果" | `ablation_v4.csv`；代码 |
| A-7 | 拒绝方式可拆成两种元层面挑战："Woher soll ich das wissen?"（针对"你已经知道"）和"Wieso, das ist doch nicht klar"（针对"你没有理由怀疑"）；低 *d*、H 不知道 *p* 的格是 R1 与 R2 的分界 | **削弱后保留**分界格这一点。原报告"T1 与 T2 第一次可区分"不对，proposal 的 A1 行和 X2 已经区分了两者；T1 列不该出现 *d* | 两种挑战的预测都是 [我们的推导] |
| A-8 | 各家对 *ja* 的条件不是一个单维强度梯度，而是两个维度：H 的认识状态（知道 / 可能知道 / 无理由怀疑）与证据的可获得性（能查到 / 就在周围） | **修正后保留**。Kratzer 1999 的"可能知道"和 K&K 2012 的"能查到"互不蕴涵；Viesel 采纳 K&M 的"not an issue"，不是"无要求"；proposal 的 T1 把 Kratzer 1999 标成 CG 预设，是错的 | Zimmermann 2011 (5)(6) [原文]；K&K 2012 (9a) [原文]；Viesel 2015: 420 |
| A-9 | 可感知的 *p*（*Oh, da ist ja der Peter!*）要求 W 的第二维：H 能否直接获得证据。把它并入低 *d* 会和路人例冲突 | **成立（附注）**。K&K 把"周围可见"和"现有信息"放在同一个 findability 条件里，所以这一维是"可获得性"，不只是知觉。Zimmermann 把惊讶归给感叹语调（K7），所以 P7 是不是 *ja* 的 puzzle 本身待定 | K&K 2012 (7)；Döring 2016 脚注 1；Zimmermann 2011 (39) |
| A-10 | 纠正语境检验：熟人 S、x_S = .85、*o* 从 .95 换成 .05，完整模型 94/100 推出 *ja* 下降，去掉 standing 14/100，去掉 accountability **0/100** | **核查新增**，推翻了原报告"accountability 在 *ja* 文献内部没有 puzzle"的说法。注意 `ja_puzzles.html` 写的是 95%/17%，种子不明；这个检验还不在 `phenomena_v4.py` 里 | A 核查的重跑 |
| A-11 | 判断数据：Döring Table 9.1 的强迫选择 Background *ja* .652、Justify *ja* .296（N = 48，博士论文版）；Seemann & Scheffler 2025 Exp 2 *ja* 把 *deshalb* 的选择率从 6.99% 提到 17.34%（N = 100）；Viesel & Freitag 2019 "ja is strongly dispreferred in RQs" | **成立**。S&S 2025 Exp 1 的转述要改：preferred vs dispreferred 主效应不显著（p = .815），显著的是交互，而且只在卫星位置；四种关系里都是不带小词的句子评分最高 | Döring 2016；Seemann & Scheffler 2025；Viesel & Freitag 2019 |

### 2.2 路线 B（理论 → 模型族）

| # | 保留的结论 | 核查判定与限定 |
|---|---|---|
| B-1 | v4 里 *ja* 的 standing 条件只出现在 `standing_warrant(params, ctx, JA)` 一处。T0（无）、T1（CG 预设，*w* = 1 − know(*x*_H)）、T2（无争议，*w* = *d*(1 − *x*_H)，v4 现状）、T3（¬*p* 被激活）、T5（K&K 可查明）只差这个函数 | **削弱后保留**。"八种分析只差 *w*"不成立：J6（Krifka 式）要加 `silence_commits`/`hearer_source`，J7（Viesel）要加关系对象、反应和 `relation` 字段，J8/T6 改的是 `response_policy_all`，J2（Kratzer）依赖 S 关于 H 的信号 *o*_S |
| B-2 | 原型（`B_theory_code/theory_space.py`）可复现：19 个原有现象 + 5 个新增现象 = **24 个**，× 100 组参数 × 3 种 CG 配置 | **成立**，计数从"21+5 / 26"改为 24（E1a/E1b 没跑） |
| B-3 | 草稿的关键预测"'Nein' 只随 H 的反对程度变化"推不出（W2 在 T2 下 .14，T5 下 .06）；能推出的是"Nein":accept 的赔率不随 *d* 变化 | **成立，但这是构造出来的**：accept 的效用为 0，"Nein"的效用为 content_warrant − cost，两者都不含 *d*，所以对所有理论都成立。它检验的是反应模型的 IIA，不检验 standing 理论 |
| B-4 | T2 不读 `neg_active`；纠正语境 X2 的数字：T2 下 P(ja \| ja∨bare) .42→.41（*d* = .05）、.23→.18（*d* = .3）、.07→.08（*d* = .9），T3 下 .47→.06 | **削弱**。Zimmermann 的 (a) 证据型与 (b) 激活型是两种可选解释，合成 J4ab = max(*d*, activation)·(1 − *x*_H) 是**我们的组合读法**，不能说"最忠实"；J4ab 没有运行 |
| B-5 | 现有现象上的不可区分对：T0 = T3（19 个原有现象上） | **成立** |
| B-6 | T1 vs T2：C5（Exp 1 的"*bek* 说服力低于 *ja*"）在 T1 下 .83，T2 下 .58；R2 在 T1 下 0，W1 在 T1 下 0 | **削弱**。这是宽先验下的稳健性比例，不是对 Exp 1 数据的拟合。准确说法：Exp 1 数据不能排除 T1，但文献判断 R2 不利于 T1 |
| B-7 | X1 反应任务里 T1、T5 与 T2、T6 在"H 新、*d* = .05、不可得"格分开（T1 accept/Nein/Woher = .04/.01/.95，T2 = .68/.20/.12，JS ≈ .38–.60）；T2 在"H 不信、*d* = .9"格预测 .06/.36/.58，即不信者回"Woher?"多于"Nein" | **成立（附限定）**：这是 40 或 60 组参数的先验平均（`oed.py` 默认 N = 60，报告写 40，未确认），没有逐组方向比例；"不信者说 Woher"依赖两种挑战理由在同一尺度上可比，这是建模选择，没有理论表态 |
| B-8 | 新意：(a) 把 use condition 写成挑战理由函数，得出分级的产出与反应；(c) 三类拒绝（"Nein" / "Woher?" / "Ja, und?"）作为识别"挑战了哪个对象"的测量 | **削弱**。(b) 嵌套比较是 RSA 模型比较的常规做法，不列为新意；"没有 *ja* 的 RSA 模型"依据非系统检索；与 Bary (2025) 的关系只能说"相容"（v4 没有共同信念集，也没有 Kaplanian context），不能说"概率实现" |
| B-9 | box lesion 同时关掉 accountability、inference 和 standing，把 CG 维度和推理维度混在一起；"box + 推理"（Qing, Goodman & Lassiter 2016 式）应单列 | 核查未反驳，保留为 [待定] |

### 2.3 Layer C（LLM 世界知识与校准）

| # | 保留的结论 | 核查判定与限定 |
|---|---|---|
| C-1 | pilot（llama3.1:8b，8 个话题 × 15 次）：平均偏差 +7.63、中位 +4.41；Ernährung +30.1、Klimawandel +18.5、Lokalkauf −9.9；SD 比中位 0.45、合并 0.54；r = .53（Fisher 95% CI [−.28, .90]），ρ = .67 | **成立**，逐项重算一致。gpt-4.1-mini 那一轮 120 行全空；原因"API key 或网络"没有日志支持，只是推测 |
| C-2 | 留一交叉验证：logit 校准后 MAE 11.04，原尺度校准 12.62，常数基线 10.32。**校准后的 LLM 在 item 层面不比"其余 7 个话题的人类均值"好** | **成立**。原始 LLM 的 10.1 不是留一结果，表里要改标签；校准变差说明 8 个点上的映射在过拟合 |
| C-3 | 人类 norming 题目"Wie sehr gilt diese Aussage Ihrer Meinung nach als allgemein anerkannt?"测的是元感知（二阶量），不是一阶同意度；LLM 温度采样 SD 是模型自身的不确定性 | **成立（附说明）**。评分者均值 SD 10.6，但置换零模型下已有 6.4，方差分解估出的真实偏移 SD 约 9.0 |
| C-4 | 用一个分组的一阶同意度分布 P(x \| 社群) 推出 *a*、local_mean、κ 和 *d*，其中 *d* = 社群间方差占比（ICC） | **削弱**。(i) 代数没错、可测；(ii) v4 里 *d* 有两个作用：G3 的权重 1 − *d* 和 standing warrant 的 *d*(1 − *x*_H)，ICC 只给前者一个理由，"*d* = ICC"仍是建模规定，还依赖社群划分；(iii) 用组间方差衡量共识或极化有先例（DiMaggio, Evans & Bryson 1996 的极化测量；组织研究里的 ICC(1)），新的只是映射到 RSA；(iv) *bekanntlich* 的锚点另需元感知数据 |
| C-5 | 13 种引出方式结果差别大：人类措辞 + 默认模板 r = .73、留一 MAE 8.8；raw 模板 + 预填 r = .49、MAE 14.6；13 种里 5 种低于基线 | **削弱**。13 个变体两两相关中位 .85，8 个 item 上的差别不显著，"大幅摆动"无法和抽样噪声分开。"token 分布与口头回答差别 ≤ 2 分"对 dispute 不成立（8.2 vs 10.5） |
| C-6 | 人类 item SD 与均值强相关（SD/√(m(100−m)) 在 0.39–0.47，r = −.87），当前 item 集上全局 κ 够用 | **削弱**。这主要是有界量表本身的性质；8 个 item 里 7 个均值在 71–87。"item 特定离散度不可识别"改为"在假设参数下功效不足"（N = 80 时检出概率 .68，N = 120 时 .85） |
| C-7 | persona 采样：只带年龄、学历时 persona 间方差占 2%；模型编造了人类数据里没有的年龄梯度（.50 vs .08） | **削弱**。年龄梯度和个体对应（.035）只在 `persona_demo` 里算过；`persona_rich` 的政治倾向和地区是每次调用随机抽的，所以它的偏差降到 +1.2 不能当作忠实度证据 |
| C-8 | 校准集模拟：情景 A（b = 0.6，τ = 0.55），m = 40 时 N = 32/40 的 SE(b) 为 .13/.12；瓶颈是残差 τ，不是校准集大小；总评分数固定时多 item、少评分者更划算，160 × 10 最好（SE .04，覆盖 .94） | **削弱**。只在 m = 40 下扫过 item 数，"30–40 名评分者"没测；"到每 item 约 20 人为止"与预算表矛盾 |
| C-9 | 单个 item 的 *d* 精度：每组 15/30/60 人时，真实 *d* ≈ .09 的估计 SD 为 .11/.08/.06 | **削弱**。只能区分"*d* ≈ 0"和"*d* > 0"，分不出低/中/高三档；所谓"小样本正偏差"其实是估计对象定义不一致（总体方差 ddof = 0 vs 无偏组间方差），到每组 60 人仍有 +.04/+.09 |
| C-10 | v4 默认参数下的敏感性网格：P(*ja*) 在 *a* = .75 时随 *d* 从 .189 降到 .079 | **削弱**。"*d* 最敏感"取决于网格：*d* = .9 那一列里 *a* 也能让 P(*ja*) 变 6 倍，两个方向的绝对变化都约 .10–.11，且相互作用。Ernährung"落在区间外"是边界情况，而且校准映射是包含它本身的样本内拟合。"不确定性传播不能纠正系统偏差"这一定性结论成立 |
| C-11 | cut（模块化）推断：先估校准模块，再把 θ 的后验抽样喂给 RSA，不让 *ja* 的行为数据改写世界知识（Plummer 2015）；PPI、DSL、mixed subjects 都要求人类标注 item 随机抽样 | **成立（附说明）**。PPI 和 DSL 的保证针对聚合量，不针对分层模型里 item 层面的 θ。原报告建议"校准集用实验 item + 若干语料 item"，与随机抽样约束冲突 |
| C-12 | 端到端小测（8 个句子，无语境、无 null）：话题层面 *ja* r = .686，*bek* .525，*sviw* .103；人类接受度与 *sviw* 选择率 −.77；位置偏差 .344/.452/.204 | **数字成立，解释削弱**。只有 8 个点，"两种信息源各管一块"是过度解读；*ja* 的 r 的 Fisher 区间 [−.03, .94] |
| C-13 | 污染探针：8B 模型把 *ja* 说成"Bestätigungspartikel"，并把文献错误归属给 Reichenbach 1937、Fleischer 1968 | **削弱**。只说明元语言知识很浅；隐式的用法知识没有测（这正是 Hu & Levy 2023 的论点），端到端 *ja* 的 r = .69 可能就来自隐式知识。Fleischer 是真实的德语语言学家，应称"错误归属"，不称"编造" |

### 2.4 删去或改正的内容（不在后文出现）

| 来源 | 被驳倒或改正的内容 | 处理 |
|---|---|---|
| A §0.3、§2、§3 P3 | "Grosz 2020 用 Maximize Presupposition 解释 *ja*/*doch* 互补" | 改为 K&K 2012 §5 转述的 Grosz（CLS 46，2010）*German doch: an element that triggers a contrast presupposition* [未核实：Crossref 没有该条目，只经 K&K 的书目和 A 核查确认] |
| A §8.2 | "accountability 只为 E3 和 community/personal CG 所需"；"accountability 与回应预判双重计价" | 前者被纠正语境检验推翻（A-10）；后者只在内容挑战上成立，v4 的 `response_effects` 里 standing 挑战与 accept 效应相同，不计价 |
| A §0.2、§8.1 | "缺的成分只有一个，就是 QUD" | 改为 Q + K，P5 还需改效用，均未实现（A-4） |
| A §3 P1 | "*p* 都是说话人自己的事"；"a 和 b 在 W 上一样" | Cedrick 例 *p* 是第三人的事；改为"H 都不知道 *p*，*d* 都低" |
| B §0.3、§7 | "T2 与 T5 只在拆开 access 与 *d* 时分开"；"T2 与 T6 只在 R1、R4、W1 上分开"；"T2 下 standing 进入 blame" | **驳倒**。T2 vs T5 已在 C5（.58 vs .70）、K1（.85 vs .41）上分开；T2 vs T6 还差在 R2（.70/.88）、C5（.58/.35）、W2（.14/1）；v4 的 `blame()` 只算 content 的 overclaim |
| B §7 | "T1 = T4 在全部现象上构造上相同" | 代码里是同一分支，T4 没有实现；说"相同"是同义反复 |
| B §8 | "JS 扫描挑出了 X1–X4 四个条件" | **驳倒**。只有 X1、X2 来自扫描；X3（话语角色）和 X4（沉默、撤回、责任）在 `oed.py` 里没有变量，是纸面论证 |
| B §6.1 | "mentalist 下 K1 消失，对 inclusive 主张有利" | 删去。K1 消失源于 v4 里"Woher?"对 H 信度的效应等于 accept，去掉 liability 后 standing 挑战对 S 无代价；mentalist 下 K2 也翻转。这是模型内部联动，不是证据 |
| B §2 J4 | "§6 显示 J4ab 同时拿下纠正语境和 hearer-new *ja*" | 删去，J4ab 没有运行 |
| B §3、§9 | "v4 是 Bary 两套结构的概率实现" | 改为"与 Bary 的区分相容" |
| B §0.2、§6.2 | "CAT（新同事的两只猫）与 BN（对路人的女儿）在所有认识类理论下取同一值，所以必须有关系维度" | 降级为"关系维度是候选解释，需要 X3 检验"：J2（Kratzer）能区分两者，familiarity 也能；CAT 原例语境 [未核实]；Viesel 说 hearer-new 的 *ja* "rather exceptional" |
| C §2.1 | Tsvilodub, Franke & Carcassi 2024（arXiv:2407.03805）"用 LLM 生成 RSA 备选" | 改为：Dale & Reiter (1995) 指称表达生成算法的神经符号实现，与只用 LLM 的基线比较 |
| C §2.1 | Zhu & Griffiths 2024 是"MCMC with people 的 LLM 版本" | 改为"迭代学习"（摘要称之为一种 MCMC 方法） |
| C §2.2 | Santurkar et al. 2023 推出"环保、健康类命题被高估" | 标为我们的外推；原文没有 |
| C §5.1 | "把 disputability 移到 item 层面是 v4 唯一要做的改动" | 还要按社群给出 local_mean 和 κ_c，`acceptance` 的含义也会从元感知变成一阶均值 |
| A、B 参考文献 | Yates et al. 2026 的作者首字母 | 本次 Crossref 核实：Harriet Yates, Bob van Tiel, Peter de Swart, Corien Bary（*Open Mind*，DOI 10.1162/opmi.a.382） |
| B 正文 | Viesel 用"他" | Yvonne Viesel，用"她" |

---

## 3 交叉点：proof of concept 候选

### 3.1 入选标准

候选要同时满足三条：(a) 路线 A：有最小对立，且对某个成分有诊断力（lesion 推掉它，或它独占一个成分；定义性的 100/0 不算）；(b) 路线 B：至少两个理论设置在它上面预测不同；(c) Layer C：它依赖的世界知识量是 LLM 层能提供、且核查后仍可信的量。三条都满足的很少，所以下表也列出只满足两条的候选，并写明缺哪一条。

### 3.2 排名总表

| 排名 | 候选 | (a) A 的诊断 | (b) B 区分的理论 | (c) 需要的世界知识量 | 满足 |
|---|---|---|---|---|---|
| 1 | **PoC-1 拒绝方式 × 可争议度**（X1；P4、R1/R2、W1、W2） | standing 的**分级**模式（不是 100/0）；两种元层面挑战 | T1/T5 vs T2/T6（低 *d*、H 新）；T2 vs T5（可得性）；T6 无"Woher?" | item 的 *d*（只需"≈0 vs >0"两档）；H 多半是否知道 *p* | a、b、c |
| 2 | **PoC-2 纠正语境 × 可争议度 × 选项集**（X2；P3、K1、HASE） | Q（激活）+ accountability（去掉即 0/100）；K（*doch*） | T2 vs T3 vs J4ab | item 的 *d*（Mate-Tee 型有争议 vs 可感知无争议） | a、b、c（*d* 只需两档） |
| 3 | **PoC-3 *ja* 的正面价值 / 冗余**（P5） | v4 的结构性缺口：*ja* 只能靠 cost 胜出 | 所有 T 在 v4 里共享这个缺口，**不区分 T1–T6**；区分的是"成本规定" vs "QUD 相对效用" | H 已知 *p* 的程度（一般知识类 *p*） | a、c；b 弱 |
| 4 | **PoC-4 锚点：*ja* vs *bekanntlich***（R4、C5、P11） | 锚点参数（H / 公众 / S）；产出交互 24% 是已知的失败 | T1 vs T2（C5 .83 vs .58，先验稳健性） | 公众接受度 *a* **和**元感知（*bek* 的锚点） | b、c；a 中等 |
| 5 | **PoC-5 话语角色**（X3；P1×P2，CAT vs BN vs 回答） | Q/R | J7 vs 认识类理论，但 J2 与 familiarity 也可能分开 | 私人事实，LLM 基本不需要 | a、b；c 不满足 |
| 6 | **PoC-6 证据可得性**（K3；P7） | W 的第二维 | T2 vs T5 | 可得性由语境操纵，Layer C 建议不让 LLM 估 | a、b；c 不满足 |
| 7 | **PoC-7 接受之后**（X4：沉默、撤回、standing 失实的责任） | accountability | T1 vs J6；T2 vs T6 | 无 | b；a 弱；c 不满足 |

### 3.3 逐个候选

**PoC-1 拒绝方式 × 可争议度**

- 在 commitment_v4 里跑：把 `B_theory_code/theory_space.py` 的 T1、T2、T5、T6 接口搬进仓库（带测试），把 `disputability` 从全局 `Params` 移到 item 层；在 *d* ∈ {.05, .9} × H ∈ {新、不信} × 可得性 ∈ {不可得、可感知} × marker ∈ {bare, *ja*, *bek*} 上算 accept/Nein/Woher，报告每组参数的**方向比例**（B 核查指出现在只有先验平均）。同时用 nested logit 替换 softmax 反应作一次敏感性检验，看 W2 的形式怎么变。
- 理论对比：低 *d*、H 新、不可得的格里，T1/T5 预测"Woher?"占优（≈ .95），T2/T6 预测接受占优（.68/.76）；T6 预测"Woher?"为 0；T5 在可感知时降低"Woher?"（K3）。
- LLM 量：每个 item 的 *d*。按 C-9，单个 item 的 ICC 只能分出"≈0"与">0"，所以 item 应选在两端：一端是 S 为权威的私人事实或常识（*d* ≈ 0），一端是社群间明显分化的命题。LLM 只用来**预筛**候选 item，最终分档以人类分组 norming 为准。
- 实验格：marker（bare / *ja* / *bek*）× *d*（低 / 高）× H 的认识状态（新但无理由怀疑 / 已表达怀疑），被试作为 H 在 {接受, "Nein", "Woher soll ich das wissen?"} 中选择；**[待定]** 是否加"Wieso, das ist doch nicht klar"（A-7）和"Ja, und?"（J7）。
- 预期模式（T2 为真时）："Woher?" 率随 *d* 单调上升，只对 *ja* 明显，对 bare 接近 0；"Nein":accept 的赔率在 *d* 上大致不变。若观察到低 *d* 格里"Woher?"也占优，则支持 T1/T5。[弱点] 赔率不变是反应模型的 IIA 性质，对所有理论都成立；它若被数据推翻，说明要换反应模型，不说明哪种 standing 理论错。

**PoC-2 纠正语境 × 可争议度 × 选项集**

- 在 commitment_v4 里跑：先把 A 核查的纠正检验（熟人 S，x_S = .85，*o* 由 .95 换成 .05）作为 R5 写进 `phenomena_v4.py`，固定种子跑 ablation；再在 `Context` 里加一个可观察字段 `neg_active`（H 刚公开说过 ¬*p*），实现 T3 与 J4ab；第三步（可选）把 *doch* 作为新词条加进 `UTTERANCES`，用 Rojas-Esponda (2014) 的 QUD 定义，看去掉 *doch* 选项时 *ja* 是否回升。
- 理论对比：T2 下纠正只在 *d* 中等时让 *ja* 小幅下降（.23→.18），*d* 很低时几乎不变（.42→.41）；T3 下无论 *d* 都大幅下降（.47→.06）；J4ab 按构造应在两种情况下都下降，但还没有运行 [我们的推导]。
- LLM 量：*d* 的两档（Mate-Tee 型"有争议的口味判断" vs 可感知、无争议的事实）。和 PoC-1 共用一套 item 预筛。
- 实验格：A 先说 ¬*p*，被试作为 B 在 *Nein, das ist ja …* / *doch* / bare 之间选；交叉 *d*（低 / 高）× 选项集（含 / 不含 *doch*）× ¬*p* 是否被说出。
- 预期模式（J4ab 为真）：¬*p* 被说出时 *ja* 在两档 *d* 下都下降；有 *doch* 时 *ja* 接近 0，去掉 *doch* 后回升但仍低于 bare。若只在高 *d* 下降，支持 T2。[弱点] Mate-Tee 例的出处是 Grosz 的 Companion 草稿（2016），原句和页码 [未核实]。

**PoC-3 *ja* 的正面价值**

- 在 commitment_v4 里跑：两种补法各做一个分支，二者都不加新潜变量：(i) S 的信息效用相对于当前 QUD 计算，bare 用于 H 已知的 *p* 时让 H 推断"S 以为我不知道"；(ii) 把 E3 的"presumed agreement"读数放进 S 的效用。两个分支都令 cost_ja = cost_bare，检验 *ja* 是否在"H 明显已知 *p*"的格里胜过 bare。通过门槛：同一个补法至少同时拿下 P5 和 P1/P2 中的一个，否则不加（proposal §1.3 的规则）。
- 理论对比：这个候选不区分 T1–T6，区分的是"*ja* 的收益由成本规定"与"由推理推出"。它是 parsimony 原则的直接检验。
- LLM 量：一般知识类 *p* 的"H 多半已经知道"程度（Layer C 的 Q4 提示）。核查说 known 这一引出方式在 8 个话题上最差（留一 MAE 14–16），而且人类 norming 没有测过它，所以要先加进 norming。
- 实验格：H 已知 *p* 的语境，bare vs *ja*，DV："S 以为我不知道吗？"和自然度评分；*p* 的已知度分三档。
- 预期模式：bare 的"S 以为我不知道"评分高于 *ja*，差距随已知度上升。[弱点] 两种补法都只改效用，但补法 (ii) 要论证为什么 S 在乎被推断为"认为我同意"（积极礼貌，Brown & Levinson 1987）。

**PoC-4 锚点：*ja* vs *bekanntlich***

- 在 commitment_v4 里跑：现有 R4、C5 加上 T1/T2 对比；补 *bekanntlich* 的可否认性回应"Das ist gar nicht bekannt"作为第四个反应。
- 理论对比：C5 在 T1 下 .83、T2 下 .58，仅为先验稳健性；现有 Exp 1 数据可以直接用来做第一次拟合比较。
- LLM 量：公众接受度 *a* 和元感知（"社会上认为它有多公认"）。注意现有 norming 测的正是元感知，所以对 *bek* 而言它是对的量，对 *ja* 的 *d* 而言是错的量（C-3、C-4）。
- 预期模式：*bek* 可以被直接否认，*ja* 只能用"Woher?"挑战；H 自己的信度对挑战 *ja* 的影响大于对挑战 *bek* 的影响。
- 地位：最适合放在第 4 阶段做拟合，不适合当 PoC 的主案例，因为产出交互（24%）是已知失败，G3 的公众汇聚又没有 *ja* 文献内的 puzzle 支撑（A §8.2，此条核查未反驳）。

**PoC-5 到 PoC-7**（不满足 (c)，列为第二梯队）

- PoC-5 话语角色：同一个 hearer-new、S 为权威的 *p*，放在"解释 *q*"/"回答问题"/"孤立"三种语境里。J7 预测 (i) > (ii) ≈ (iii)。必须把熟悉度和"S 是否知道 H 不可能知道"固定住，否则 J2 和 familiarity 也能产生同样的差别（B 核查第 5 条）。它需要新机制（关系对象或 Q），所以排在 PoC-3 的 QUD 补法之后：如果 PoC-3 采用 QUD 相对效用，PoC-5 可以共用同一个 QUD 表示。
- PoC-6 可得性：*Da ist ja …* 面对面 vs 电话；可得性由语境操纵。要用书面刺激和有声刺激区分粒子与感叹语调（K7）。
- PoC-7 接受之后：J6（沉默即承诺、source commitment）在代码里没有实现，`blame()` 没有 standing 项，所以 T2 vs T6 的"standing 责任"预测要先实现再谈。Yates et al. (2026) 的 fEMG 范式可作测量参考。

---

## 4 层与层之间的冲突

| # | 冲突 | 涉及 | 现状与建议 |
|---|---|---|---|
| K-1 | **QUD / 关系维度与 parsimony 原则。** A 和 B 都说路人例、回答例、纠正例需要 Q 或关系对象；作者的原则禁止手写的类别潜变量 | A-4、B §6.2、PoC-2/3/5 | `neg_active` 和 `relation ∈ {explain, answer, none}` 若作为**可观察、由实验操纵**的话语状态，不是潜变量，可以接受；但到语料检验时它们要靠标注，就变成了手设类别。*doch* 是一个新词条，符合"marker 只在词汇上不同"。建议：Q 只以"当前问题 / ¬*p* 是否已被公开说出"这类可从话语历史计算的量进入；关系对象单列一个对象，暂不进主线 |
| K-2 | ***d* 的双重角色。** Layer C 能给出最好定义的量是 ICC，它只说明 G3 的权重 1 − *d*；而 A 认为 G3 没有 *ja* 文献内的 puzzle 支撑。真正驱动 *ja* 产出和反应的是 standing warrant 里的 *d*(1 − *x*_H)，它没有可测的定义 | C-4、A §8.2、B J4ab | 这是三层之间最大的缝。选项：(i) 两个角色拆成两个量，warrant 里的量用"H 有没有理由怀疑"的 norming 直接测；(ii) 保持一个 *d*，但论证 ICC 同时决定"H 有没有理由怀疑"[我们的推导]；(iii) B 的 J4ab 把 *d* 变成随对话更新的量，进一步偏离 ICC。见 §6 决策 D-3 |
| K-3 | **"H 是否知道 *p*"没有模型槽位。** T1、T5 用 know(*x*_H) = max(2*x*_H − 1, 0) 由信度代理"知道"，B 拒绝了二值的"H 是否接触过 *p*"变量（违反原则）；而 C 把 P(K_H *p*) 列为要 LLM 估的第 3 优先量，并想把它放进 local_mean 的先验 | B §10.1、C §1.1 | 两种做法不一致：要么 LLM 的已知度通过 local_mean 进入 x_H 的先验（C 的方案），T1 的"知道"就和"相信"混在一起；要么承认"知道"需要另一个维度。建议先按 C 的方案，并在 PoC-1 里检验 T1 在这种代理下是否还能和 T2 分开 |
| K-4 | **LLM 的精度不够 PoC 要的分辨率。** pilot 在 item 层面没有超过常数基线（C-2）；单个 item 的 *d* 只分得出两档（C-9） | C-2、C-9、PoC-1/2 | PoC 和第一轮实验**不依赖** LLM：item 选在 *d* 两端，由人类分组 norming 定档；LLM 只用于预筛和后续推广 |
| K-5 | **校准集要随机抽样，实验 item 是挑出来的** | C-11 | 校准集从一个预先定义的 item 池里随机抽；实验 item 另行挑选，单独 norming，不进入校准映射的估计 |
| K-6 | **lesion 证据有一部分是构造出来的。** R1、R4、A3 的 100/0 是定义性后果（A-6）；W2 的赔率不变也是构造的（B-3）；mentalist 下 K1 的消失来自代码联动（§2.4）。outline_v4 的案例 1 恰恰靠 R1 | A-6、B-3、outline_v4 | 论文和 poster 里把这些改写为"定义的后果"，经验论证改放在分级模式（"Woher?" 随 *d* 上升、纠正语境的分级下降）上 |
| K-7 | **accountability 的地位。** A 原报告说它在 *ja* 文献里没有 puzzle；A 核查的纠正检验显示去掉它即 0/100；B 核查又指出 v4 里 standing 挑战对 S 的代价全部来自 liability，"Woher?"对 H 的信度效应等于 accept | A-10、§2.4 | 纠正检验支持 accountability，但这个支持依赖"standing 挑战只通过 liability 计价"这一建模选择。PoC-2 要附一次检验：给 standing 挑战一个独立于 liability 的说服损失，看 0/100 是否还在 |
| K-8 | **# 与分级。** 文献判断是二值 #，模型给分级偏好；A 的"# = 备选竞争"被削弱（A-5） | A-5、proposal §1.3 [弱点] | 不再声称"# 多半来自竞争"。实验上用选项集操纵（PoC-2）检验竞争能解释多少；论文里给出产出概率到可接受度的链接函数 [待定] |
| K-9 | **端到端基线的污染。** M3（LLM 直接判断 *ja*）在 8 个话题上 *ja* r = .69，可能来自隐式用法知识；8B 模型的元语言探针浅，不能外推到 70B 或商用模型 | C-12、C-13 | M3 只在新构造的 item 和新语境上比较；"LLM 先验 + RSA 胜过端到端"作为 proposal 的卖点要谨慎，[弱点] |
| K-10 | **社会意义（E3）的来源。** A 说 *ja* 在 v4 里没有正面价值，E3 是选择效应（*ja* 有风险，所以只有认定 H 同意的 S 才用）；outline 案例 2 把 E3 讲成积极礼貌 | A-1、outline_v4 案例 2 | 两者不矛盾，但 S 为什么愿意冒这个险，目前只能由成本参数回答。PoC-3 的结果决定案例 2 怎么写 |

---

## 5 分阶段计划

```
阶段 0  整理（1 周）
   R2 改标签；R5 纠正检验进 suite；Grosz 引用改正；disputability 移到 item 层；
   theory_space 接口进仓库并写测试；design_analysis 改接 v4
        │
阶段 1  PoC 模拟（2–3 周）
   S1 PoC-1 反应网格 × T1/T2/T5/T6，逐组方向比例 + nested logit 敏感性
   S2 PoC-2：T3 / J4ab（neg_active），accountability 计价检验；可选加 doch
   S3 PoC-3：两种效用补法，cost_ja = cost_bare 下 ja 能否胜出
   S4 model recovery：用 S1/S2 的设计格，参与者数 40/80/120
        │  产出：哪些格有区分力、需要哪些世界知识量、要几档 d
        ▼
阶段 2  norming + LLM 校准（与阶段 1 后半并行，3–4 周）
   2a 定义 item 池（≥ 120 个命题，含明显分化的命题）
   2b 人类 norming：一阶同意度 + 分组变量（政治自我定位等）+ 元感知 + 已知度
      随机抽 40–80 个做校准集；实验 item 另行 norming
   2c LLM：2–3 个开源模型（至少一个 70B 级、一个训练语料公开）+ 1 个商用做稳健性；
      提示 3 种改写、选项平衡、bare 命题；泄漏检验（bare vs 带 ja/bek）
   2d 校准模型（LLM 层 + 人类层 + 评分者偏移），cut 推断
        │  产出：item 层的 a、μ_c、κ、d 后验；LLM 能否超过常数基线
        ▼
阶段 3  实验（预注册，4–6 周）
   E1 = PoC-1（反应任务），E2 = PoC-2（纠正产出 + 选项集）
   E3（条件性）= PoC-3 的评分任务，只有当 S3 的某个补法通过门槛时才做
   都含 null 选项（bare 与沉默的区分见 D-8）
        │
阶段 4  拟合与模型比较
   嵌套比较 T1 / T2 / T3 / J4ab / T5 / T6（参与者留出的 ELPD）
   世界知识输入：M1 人类 norming，M2 校准后 LLM；对照 M3 端到端 LLM
   残差诊断：哪些格对世界知识敏感，哪些由推理结构决定
```

依赖关系：

| 步骤 | 依赖 | 阻断条件 |
|---|---|---|
| S1–S3 | 阶段 0 的 item 层 *d* 与 theory 接口 | 无 |
| S4 model recovery | S1、S2 选出的格 | 若 80 名被试下 T1 vs T2 的恢复率低于约 .8 [待定阈值]，重设计格 |
| 2a item 池 | S1 决定需要几档 *d* 与哪些量 | 若 S1 显示 T1 vs T2 不依赖 *d* 的精确值，只需两档 |
| 2b 校准集 | 2a | 必须随机抽样（K-5） |
| 阶段 3 | S4 通过；实验 item 的 *d* 两档由 2b 确认 | 实验 item 不依赖 LLM（K-4） |
| E3 | S3 通过门槛 | S3 失败则 P5 写进 discussion，作为模型的已知缺口 |
| 阶段 4 的 M2 | 2d 的 LLM 至少在留一验证下超过常数基线 | 否则 M2 只作为"未来工作"，主分析用 M1 |

---

## 6 需要作者拍板的决定

| # | 决定 | 选项 | 建议 |
|---|---|---|---|
| D-1 | PoC 主案例 | PoC-1、PoC-2、PoC-3 中选一或二 | **PoC-1 + PoC-2**：三条标准都满足，v4 只需加可观察的 `neg_active`。PoC-3 作为 parsimony 检验并行跑，但不作为 poster 主图 |
| D-2 | v4 的 *ja* warrant 是否改为 J4ab | 保持 T2 / 改 J4ab / 两者都作为配置 | **两者都作为配置**，在阶段 4 比较；论文里把 J4ab 标为"我们对 Zimmermann 两种解释的组合读法" |
| D-3 | *d* 的定义 | 一个 *d* = ICC / 拆成 ICC（G3）与"有无理由怀疑"（warrant）两个量 / 保持手设 | **先拆成两个量**，各自用 norming 测；如果两者在 item 上高度相关，再合并。这样 ICC 不必承担它没有理由承担的角色（K-2） |
| D-4 | QUD 和关系对象进不进主线 | 都进 / 只进 Q（`neg_active`、当前问题）/ 都放扩展 | **只进 Q**，以可观察话语状态的形式；关系对象等 PoC-3/5 有结果再定 |
| D-5 | 反应集 | 三选（accept / Nein / Woher）/ 加"nicht klar"/ 加"Ja, und?" | **三选 + "Ja, und?"**："nicht klar"与"Woher?"在被试看来可能过近，先在 pilot 里测两者能否区分 |
| D-6 | R1/R4/A3 在论文里的写法 | 作为证据 / 作为定义的后果 | **作为定义的后果**，经验论证放到"Woher?"随 *d* 的分级上（K-6） |
| D-7 | LLM 在 proposal 里的角色 | 工具（先验）/ 对照（端到端）/ 两者 | **工具为主、对照为辅**；明说 pilot 在 item 层面还没超过常数基线，第一轮实验不依赖 LLM |
| D-8 | null utterance 指 bare 还是沉默 | bare / 沉默 / 两者 | **两者**（proposal 已建议）：bare 是产出基线，沉默只在 PoC-7 用到 |
| D-9 | 校准集规模与分配 | 40 × 45 / 80 × 20 / 160 × 10 | **80 × 20 起步**：模拟里多 item 更划算，但 *d* 需要分组数据，每组人数不能太少；160 × 10 在 *d* 上不可用 |
| D-10 | 语料检验 | 主线 / 远期 | **远期**：话语关系混杂可能吸收全部效应（C §8.3） |
| D-11 | 是否请原作者确认读法 | Viesel / Döring / K. Kaufmann | **先请 Viesel**（关系维度与 R2 归因），其次 Döring（拒绝不对称与 Krifka 式读法） |
| D-12 | "box + 推理"是否单列 | 是 / 否 | **是**：把 CG 维度和推理维度拆开，lesion 矩阵才能对上 Geurts 的定义（B-9） |

---

## 7 还缺什么

### 7.1 没读到原文的文献

| 文献 | 现在的依据 | 影响 |
|---|---|---|
| Lindner 1991（p. 173 的激活定义） | 转引 Zimmermann 2011 | T3/J4ab 的出处 |
| Jacobs 1991（J-ASSERT，"neither believes … nor considers"） | 转引 Döring 2016 | T3 是否乘 *d* |
| Kratzer 1999（"might know"） | 转引 Zimmermann 2011 (6)；讲义链接 | J2；proposal T1 的错标 |
| Kratzer & Matthewson 2009 | SULA 5 讲义，全部转引 | J1 的"firmly established"；措辞和页码要对照 Viesel p. 6 与 Döring p. 15 |
| Gutzmann 2009 | 经 Viesel 2015 (1a) 转引 | T6/J8 |
| Grosz（CLS 46, 2010）与 Grosz 的 Semantics Companion 草稿（2016） | 经 K&K 2012 书目、项目笔记 | Maximize Presupposition 论证；Mate-Tee 例、嵌入例 (22) |
| Asher & Lascarides 2013、Bary 2025 | 只读摘要 | 新意主张的对比对象（outline 也列为待读） |
| Anderson 2021 | 只确认网页 | "没有拒绝"未核对 |
| Northrup 2014（日语 *yo*/*ne*，"grounds for commitment"） | 只确认网页 | 可能是 standing 对象最接近的先例，B 建议精读 |
| Rieser 2017、Schneider 2022 | 摘要 | "没有 *ja* 的 RSA 模型"的检索依据 |
| Clark & Marshall 1981、Qing, Goodman & Lassiter 2016 | 数据库未命中（后者被 Degen 2023 引用） | P2/P3 的出处；QGL 是 B-9 的参照 |
| Bliese (2000) 的 ICC(1) 章节 | 仅经 C 核查提及，本次 Crossref 没有 DOI [未核实] | C-4 的先例；DiMaggio, Evans & Bryson (1996, *AJS* 102(3), DOI 10.1086/230995) 本次已核实 |
| Krifka 2026、Levinson 2026 等 *Theoretical Linguistics* 52 讨论 | 只确认题目和 DOI | 时机论证 |

### 7.2 没有核实或没有运行的结论

- 例句出处：两只猫（*Wir haben ja zwei Katzen*）、Mate-Tee、Zeppelin、Grosz (22) 都 [未核实]；CAT 的原例语境决定 PoC-5 的论证强弱。
- 没有运行的配置：J2、J4ab、J6（T4）、J7、T6b；`oed.py` 的参数组数是 40 还是 60 未确认；X1 格只有先验平均，没有逐组方向比例。
- 纠正检验的种子不明（94% vs 95%、14% vs 17%），要在 R5 里固定。
- 没有任何 item 集能区分"接受度相同、社群分歧不同"，所以 dispute 提示到底测没测到 *d*，以及 *d* 与 *a* 的敏感性谁大，都还没法回答（C-5、C-10）。
- 70B 级开源模型和商用模型都没测；gpt-4.1-mini 那一轮没有日志。
- 隐式污染没有测（C-13）。
- 反应模型的 IIA 假设没有检验（B-3）。
- 旧的 model recovery（mentalist vs inclusive 恢复率 .99/.51）来自 `commitment_model.py`，不是 v4。

### 7.3 没有覆盖的现象

- *doch* 作为备选（K）在模型里不存在，PoC-2 的选项集论证要先实现它；*wohl*、"wie du weißt"同样缺。
- 重读的 JA/DOCH、句类（疑问、祈使）、嵌入、粒子组合（*ja doch*）：三层都建议排除，但没有一层给出"排除后对主张的影响"。
- 说话人权威 ω：proposal 用它解释两只猫例，Layer C 建议实验操纵、不让 LLM 估，但 PoC 里还没有一个格操纵它。
- ¬*p* 话语：outline 列为局限，PoC-2 的"A 先说 ¬*p*"实际上需要 H 方的 ¬*p* 承诺进入模型。
- 产出交互（strong goal 在群体同意时更多用 *bek*，模型只推出 24%）：没有一层提出解释。
- 社会意义（E3、C2）的人类数据：一项都没有。
- 议会速记中的插话作为 R1/X1 的语料对应物（C §8.2）：只是想法，[未核实] 有无先例。
- 跨语言对照（日语 *yo*/*ne*、荷兰语 *toch*）：只在 Northrup 2014 处提到，没有检索。

---

## 参考文献（本文件直接引用、并经各层核查或本次 Crossref 核实者）

- Brown, P., & Levinson, S. C. (1987). *Politeness*. CUP. https://doi.org/10.1017/CBO9780511813085
- DiMaggio, P., Evans, J., & Bryson, B. (1996). Have Americans' social attitudes become more polarized? *American Journal of Sociology* 102(3). https://doi.org/10.1086/230995 [本次 Crossref 核实]
- Döring, S. (2016). *Modal particles, discourse structure and common ground management*. Dissertation, HU Berlin. https://doi.org/10.18452/19449
- Döring, S., & Repp, S. (2019). The modal particles *ja* and *doch* and their interaction with discourse structure. In *Experiments in Focus*. De Gruyter. https://doi.org/10.1515/9783110623093-002
- Geurts, B. (2024). Common ground in pragmatics. *Stanford Encyclopedia of Philosophy*. https://plato.stanford.edu/entries/common-ground-pragmatics/
- Grosz, P. G. (2010). German *doch*: an element that triggers a contrast presupposition. *Proceedings of CLS* 46. [未核实：无 DOI，经 K&K 2012 书目]
- Hu, J., & Levy, R. (2023). Prompting is not a substitute for probability measurements in large language models. *EMNLP*. https://doi.org/10.18653/v1/2023.emnlp-main.306
- Kaufmann, M., & Kaufmann, S. (2012). Epistemic particles and performativity. *SALT* 22. https://doi.org/10.3765/salt.v22i0.2635
- Krifka, M. (2015). Bias in commitment space semantics. *SALT* 25. https://doi.org/10.3765/salt.v25i0.3078
- Plummer, M. (2015). Cuts in Bayesian graphical models. *Statistics and Computing* 25. https://doi.org/10.1007/s11222-014-9503-z
- Rojas-Esponda, T. (2014). A QUD account of German *doch*. *Proceedings of SuB* 18. https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/view/322
- Schlenker, P. (2012). Maximize Presupposition and Gricean reasoning. *Natural Language Semantics* 20(4). https://doi.org/10.1007/s11050-012-9085-2
- Seemann, H., & Scheffler, T. (2025). German modal particles as discourse signals. *Dialogue & Discourse* 16(1). https://doi.org/10.5210/dad.2025.101
- Viesel, Y. (2015). Discourse structure and syntactic embedding: The German discourse particle *ja*. *Proceedings of the 20th Amsterdam Colloquium*. https://doi.org/10.53437/afbmxx94
- Viesel, Y., & Freitag, C. (2019). *Wer kann denn schon ja sagen?* *Zeitschrift für Sprachwissenschaft* 38(2). https://doi.org/10.1515/zfs-2019-2003
- Yates, H., van Tiel, B., de Swart, P., & Bary, C. (2026). The effect of hearsay on speaker commitment: An fEMG study. *Open Mind*. https://doi.org/10.1162/opmi.a.382 [本次 Crossref 核实作者]
- Zimmermann, M. (2011). Discourse particles. In *Semantics* (HSK 33.2). De Gruyter. https://doi.org/10.1515/9783110255072.2012

其余文献沿用各层报告的参考列表，并按 §2.4 的改正处理。
