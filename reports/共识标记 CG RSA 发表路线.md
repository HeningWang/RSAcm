# SCiL 与 CogSci 该并行，而非接力

**“先在 SCiL 做定性原型，再在 CogSci 补证据，最后合成期刊”这条路线在 2027 年能走通，但必须改成同一投稿季里的分工，不能前后接力。** 根据往年周期推断，SCiL 2027 的截稿日落在 2027 年 1 月下旬到 3 月中旬，CogSci 2027 约在 2 月 1 日；两边都在 4 月出结果。SCiL 的论文会在会前进入 ACL Anthology，CogSci 则不接受与在其 proceedings 发表时已经发表的会议论文实质重叠的稿件。所以等 SCiL 的结果出来再设计 CogSci 实验，时间上做不到；两篇内容太像，规则上也不允许。可行的做法是：SCiL 投一篇纯模型稿，用“为什么要把已知的东西再说一遍”这个冗余难题作切入，给出含 null utterance 的 CG-RSA 原型，以及单一强度尺度和 per-marker offset 都推不出的定性预测；CogSci 投一篇以预注册实验为主体的稿子。实验采用 2（听者是否已知 p）× 4（null / bare / ja / bekanntlich）的第三人称设计，N ≈ 240，Prolific 费用约 850 英镑；粗略模拟显示，5 分大小的 marker × 语境交互效应的功效约为 .82。期刊稿在 2027 年底投出，现实的出版年份是 2028。向 Franke 推销时，最合适的框架是把共识标记当作 CRC 1718 项目 A1 的测试案例。A1 的核心问题之一是听者是否区分 CG 信息的来源与地位；ja 标示说话人与听者共享，bekanntlich 标示社群公知，正好落在这个问题上。主要风险有四个：与 A1、B1 成员的工作重叠；采纳效应只有约 5 分；LE2026 摘要中“低语用争议下打折”的说法需要撤回；原型的预测对 CG 先验敏感。**2026 年 12 月 1 日应设一个 go/no-go 决策点**：原型的预测如果在参数扫描下保持符号稳定，就两线并投；否则只投 SCiL，实验顺延。

## 截稿只差几周，三步走得改成同季分工

### 两个截稿都挤在 2027 年 1–3 月

截至 2026 年 10 月中旬，SCiL 主页只列到 2026 年，没有发布 2027 年的主办地、日期或征稿 ([SCiL home](https://websites.umass.edu/scil/))。过去四届的截稿日分别是 **2023 年 2 月 22 日、2024 年 1 月 26 日、2025 年 1 月 31 日和 2026 年 3 月 12 日（延期后）**，会期在 6 月中旬到 7 月初之间 ([SCiL 2023](https://websites.umass.edu/scil/scil-2023/); [SCiL 2024 CFP](https://sites.uci.edu/scil2024/); [SCiL 2025 CFP](https://wellesley-easel-lab.github.io/SCiL2025/cfp.html); [SCiL 2026](https://sites.google.com/view/scil2026))。2027 年有两个可能的同址会议：LSA Linguistic Institute 将于 6 月 27 日至 7 月 23 日在 Eugene 举行 ([UO LSA 2027](https://center.uoregon.edu/LSA/2027/))，ACL 2027 将于 8 月 17–22 日在京都举行 ([ACL 2027](https://2027.aclweb.org/))，但没有任何来源把 SCiL 与其中之一挂钩。如果 SCiL 回到 LSA Institute 的模式，截稿多半在 1 月下旬或 2 月；如果继续跟 ACL 走，就可能像 2026 年一样推迟到 3 月甚至 4 月。这一段是推断，**实际规划应以 2027 年 1 月 20 日前备好 SCiL 稿件为准，并从 11 月起关注 SCiL 网站和 LINGUIST List**。

CogSci 2027 已经确定于 **2027 年 7 月 28–31 日在 Bilbao 的 Euskalduna 会议中心**举行，截稿日尚未公布 ([CogSci 2027](https://cognitivesciencesociety.org/cogsci-2027/))。2026 年那一轮于 2 月 2 日截稿，4 月初出结果，5 月 8 日交 camera-ready。正文上限 6 页，参考文献不限，采用双盲评审 ([CogSci 2026 Submissions](https://cognitivesciencesociety.org/?p=216392))。照此推断，2027 年的截稿约在 2 月 1 日前后。这意味着从今天（2026 年 10 月 17 日）算起，**只有大约 15 周可以完成实验设计、Prolific 数据收集和分析**；而 SCiL 的审稿意见要到 4 月才有，根本赶不上用来改进 CogSci 实验。

### 存档与重叠规则决定了怎样分工

SCiL 的完整论文是 8 页 ACL 格式、匿名评审，录用后会在会前同时发表在开放获取的 SCiL proceedings 和 ACL Anthology 中；投稿必须是原创、完成且未发表的工作。另有一个 2 页摘要通道，只收入 SCiL proceedings，不进 ACL Anthology，并且允许展示已在其他受众不同的会议上报告过的工作 ([SCiL 2026](https://sites.google.com/view/scil2026); [SCiL 2025 CFP](https://wellesley-easel-lab.github.io/SCiL2025/cfp.html))。征稿要求有实质性的计算或数学建模成分，没有说必须有新数据。纯模拟的 RSA 论文有先例：Anderson (2021) 在 SCiL 发表的 CG 更新系统完全没有被试数据 ([Anderson 2021](https://aclanthology.org/2021.scil-1.22))。从标题看，SCiL 2023–2026 各卷中没有一篇讨论 common ground、预设或话语小品词 ([ACL Anthology SCiL](https://aclanthology.org/venues/scil/))，这个题目在 SCiL 上有新颖性。

CogSci 一侧有两条规则必须同时考虑。第一，学会明确说 proceedings 不算存档出版物，同一工作以后可以投期刊，并建议期刊版至少增加 30% 的新内容。第二，学会不考虑与投稿时或其 proceedings 发表时已在期刊或其他会议上发表的论文**实质重叠**的稿件 ([CSS Submissions FAQ](https://cognitivesciencesociety.org/?p=217565))。SCiL 论文约在 6 月上线，早于 CogSci proceedings 的 7 月，所以 CogSci 稿必须是一篇主体不同的论文。期刊端也有约束。Glossa Psycholinguistics 把经同行评审的会议论文集列为“先前发表” ([Glossa Psycholinguistics](https://journalpub.escholarship.org/glossapsycholinguistics/))；Semantics & Pragmatics 要求稿件此前未发表 ([S&P submissions](https://semprag.org/index.php/sp/about/submissions))。合起来看：**CogSci 稿对后续期刊几乎没有负担，一篇完整的 SCiL Anthology 论文则可能被部分期刊视为先发表**。

由此得出的分工是：SCiL 稿负责“模型与理论”，内容包括冗余难题、原型、参数扫描下的定性预测，以及与单一尺度、offset 的结构对比；现有数据只作为动机性观察，不报告任何新实验。CogSci 稿负责“新证据”，主体是预注册的 null utterance 实验和确认性分析。模型在 CogSci 稿中只用不到一栏简述，以第三人称、匿名的方式引用 SCiL 投稿，不复用文字和图。CogSci 的建模类论文先例也支持这种做法：Qing, Goodman & Lassiter (2016) 的 CG-RSA 就是一篇没有数据的 CogSci 论文 ([Qing et al. 2016](https://escholarship.org/uc/item/0vf8t36v))。

### 推荐时间表与决策点

下表的日期中，凡标“推断”者都依据往年周期，需在官方征稿发布后核对。

| 时间 | 任务 | 决策点 |
|---|---|---|
| 2026 年 10 月下旬 | 与 Franke 首次会面：确定分工、作者名单、与 A1/B1 的边界、投稿方案 | 选定方案甲（两篇完整稿并投）或方案乙（SCiL 摘要 + CogSci 完整稿） |
| 11 月 | 用 memo 或 WebPPL 实现原型并做先验预测扫描；为 16 个新 topic 做 norming（N ≈ 100）；起草预注册；确认伦理审批是否覆盖新设计 | — |
| 11 月下旬起 | 关注 SCiL 2027 征稿；CogSci 投稿系统约在此时开放（推断） | — |
| **12 月 1 日** | **go/no-go** | 双滑块交叉和 k_H × marker 交互在扫描下符号稳定吗？topic 是否已完成 norming？ |
| 12 月上旬 | Pilot（N ≈ 30）：检验 CG 滑块的敏感性，以及 null 和 bekanntlich 在书面情景中是否自然 | 滑块过平时改用产出式测量 |
| 12 月中旬或 1 月初 | 在 OSF 预注册；主实验 Design A（N ≈ 240），可选 Design C（N ≈ 120） | — |
| 12 月 | 写 SCiL 稿的主体（模型和模拟此时已完成） | — |
| 2027 年 1 月 | 分析数据，写 CogSci 稿；约 1 月 20 日 SCiL 稿定稿 | — |
| 约 2 月 1 日 | CogSci 2027 截稿（推断） | — |
| 1 月下旬至 3 月中旬 | SCiL 2027 截稿（推断） | — |
| 2–4 月 | Design B（第二人称说服，测信任和事后知识）；向 AMLaP 或 XPRAG 2027 投非存档摘要（推断截稿在 3–4 月） | — |
| 4 月 | 两边出结果 | 启用下表中的备选路线 |
| 6–8 月 | SCiL 会议；7 月 28–31 日 CogSci Bilbao | — |
| 9–11 月 | 写期刊稿：加入 LOTO/Bayes factor 定量比较和零参数留出预测 | — |
| 2027 年 12 月 | 投 Open Mind（或 Cognitive Science、Glossa Psycholinguistics） | 出版预计在 2028 年 |

### 四条备选路线

| 情形 | 应对 | 理由 |
|---|---|---|
| 12 月 1 日原型预测不稳，或 1 月前无法完成实验 | 只投 SCiL 2027 模型稿；实验移到 2–4 月，数据先投 AMLaP/XPRAG 2027（非存档），再投 CogSci 2028（约 2028 年 2 月截稿）或直接投期刊 | 保住原定顺序，代价是期刊推迟到 2028 年投稿 |
| Franke 希望尽量减少期刊的先发表约束 | 方案乙：SCiL 投 2 页摘要（不进 Anthology），CogSci 投“模型 + 实验”的完整稿 | CogSci 本来就常见“模型加数据”的 6 页稿，例如 Carcassi, Wang, Cummins & Franke (2026) ([eScholarship](https://escholarship.org/uc/item/2bq1d71z))；期刊端的摩擦最小 |
| SCiL 2027 截稿过早、未举办，或更想面向语义学受众 | 改投 SuB 32（推断约 3 月截稿，proceedings 存档） | SuB 发表过 use-conditional RSA 和 CG-RSA，例如 [Qing & Cohn-Gordon 2019](https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/view/610)、[Scontras & Tonhauser 2025](https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/view/1286) |
| 4 月 SCiL 或 CogSci 被拒 | 模型并入期刊稿，或投 SemDial 2027 长文（推断约 6 月截稿；CG 是其明确列出的议题）；数据作为期刊稿主体，在 AMLaP/XPRAG 报告 | SemDial 2026 的征稿列出了 common ground ([SemDial 2026](https://semdial2026.github.io/)) |

SALT 37 已确定于 2027 年 6 月 9–11 日在宾夕法尼亚大学举行 ([SALT](https://saltconf.github.io/))，但按往年推断截稿在 2026 年 12 月，来不及，不建议投。

## 把项目挂在 A1 的“来源与地位”问题上

Franke 是图宾根大学语用学与语言学教授，领导 Cognitive Science & Pragmatics Lab ([主页](https://michael-franke.github.io/heimseite/))。他目前投入最大的机构项目恰好以 common ground 为主题：他是 **DFG CRC/SFB 1718“Common Ground: Cognition – Grammar – Communication”的副发言人**，并与 Todd Snider 共同主持项目 **A1“Probabilistic Reasoning about Common Ground”** ([CRC 1718](https://uni-tuebingen.de/en/research/core-research/collaborative-research-centers/crc-common-ground/); [A1](https://uni-tuebingen.de/en/research/core-research/collaborative-research-centers/crc-common-ground/projects/a1-franke-snider))。A1 把 CG 看作推断出来的，而不是事先给定的；它主张用最小化、资源理性的模型取代无限嵌套的信念；它明确提出的问题之一是：**听者是否平等对待所有 CG 信息，还是区分信息的来源或地位**。学院关于 CRC 获批的新闻稿直接把 ja 和 doch 列为指涉 CG 的语言手段 ([Faculty news](https://uni-tuebingen.de/en/fakultaeten/philosophische-fakultaet/fakultaet/aktuelles/newsfullview-aktuelles/article/common-ground-kognition-grammatik-kommunikation-neuer-sonderforschungsbereich-im-bereich-der-sprachwissenschaft))。ja 标示二元组共享，bekanntlich 标示社群公知，soviel ich weiß 标示说话人个人的有限知识，这组对比几乎是为 A1 的“来源与地位”问题量身定做的。

合作关系本身并不新。Hening 是 Franke 发表列表上三篇论文的合作者 ([主页](https://michael-franke.github.io/heimseite/))；现有的共识标记管线也已经以 Wang、Guo、Franke 三人的名义写进 LE2026 摘要 ([LE2026-abstract.tex](../writing/abstract/LE2026-abstract.tex))。因此新系列应定位为对 LE2026 工作的**继承与修正**，而不是另起炉灶，作者名单中是否继续包含 Yuhan Guo 需要在首次会面时说清楚。

与 CRC 成员可能重叠的地方有三处，宜事先摊开。第一，A1 的工作人员包括 Amelie Rüeck 和 Ido Benbaji，其中 Rüeck 的方向是 RSA 中的概率推理。检索结果里还出现过一份图宾根工作坊日程，其中有 Rüeck、Snider 与 Franke 合作的报告，题为“Accessibility of At-Issue and Not-at-Issue Information in Common Ground”；目前只知道标题，原链接已失效 ([检索所得日程](https://uni-tuebingen.de/securedl/sdl-eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpYXQiOjE3ODgzNDQ0MDgsImV4cCI6MTc4ODQzNDQwOCwidXNlciI6MCwiZ3JvdXBzIjpbMCwtMV0sImZpbGUiOiJmaWxlYWRtaW4vVW5pX1R1ZWJpbmdlbi9TRkIvU0ZCXzE3MTgvUERGcy9BNC1wcm9ncmFtLTMxMDgyNi5wZGYiLCJwYWdlIjoyOTc5NDJ9.nFXszsPv1sARwBi51_LZoTQhHVp53_IadxUuvxbALGI/A4-program-310826.pdf))。ja 通常被分析为 not-at-issue，所以这条线与本项目最接近。第二，**B1“Lexical Common Ground Management: Particles in Processing and Diachronic Development”**（Axel-Tober 与 Stolterfoht 主持，研究人员包括 Jennifer Hüge 和 Fabian Schlotterbeck，关联成员 Hannah Seemann）用自定步速阅读和历时研究考察小品词，项目页面没有提到 RSA 或概率建模；它还列出了一场 2027 年的工作坊“Zooming in on Modal Particles” ([B1](https://uni-tuebingen.de/en/research/core-research/collaborative-research-centers/crc-common-ground/projects/b1-axel-tober-stolterfoht))。Schlotterbeck 是 Hening 的 SCiL 2023 合作者 ([2023.scil-1.10](https://aclanthology.org/2023.scil-1.10/))；Seemann 是 ja 与 deshalb 实验的作者之一 ([Seemann & Scheffler 2025](https://aclanthology.org/2025.dnd-16.1.pdf))。第三，C3（Dang-Anh 与 Rapp）研究公共话语中策略性的 CG 更新 ([CRC projects](https://uni-tuebingen.de/en/research/core-research/collaborative-research-centers/crc-common-ground/projects/))。最稳妥的定位是 **A1 × B1 的桥梁项目**：用 A1 的概率 CG 推断来解释 B1 研究的小品词现象，补上 B1 缺少的建模，而不是与它重复。期刊阶段可以考虑邀请 Snider 加入，以覆盖 at-issueness 这一侧；B1 的 2027 工作坊则是天然的报告场合。

在框架选择上，Franke 2020–2026 的发表重心有两个：一是 QA 和论证中的目标与 ToM 推断，二是把 LLM 当作研究工具和研究对象 ([主页](https://michael-franke.github.io/heimseite/))。研究笔记比较了五种框架，排序大致是：“为何断言已知内容”这一理性难题 ≈ 加入 CG 备选的论证 RSA ＞ 从 CG 标记推断说话人类型的警觉听者 ＞ 多轮 CG 更新 ＞ LLM 对比。推荐的表述是：**共识标记是概率 CG 推理的测试案例。把 p 标成已知，在认知维度上没有提供信息，所以它的效果只能经由目标推断和论证推断起作用；这解释了为什么 ja 和 bekanntlich 同样推高被推断的目标；bekanntlich 主张的是公共或社群来源，这会引出额外的警觉步骤，从而压低采纳。**这个表述同时接上 Franke 组近期的四条线索。Warstadt, Agha & Franke (2026) 发现，相关性直觉并不纯粹是认知性的 ([Open Mind](https://doi.org/10.1162/OPMI.a.332))。Rohde et al. (2022) 表明，说话人决定开口这件事本身就让听者预期内容有信息量 ([Open Mind](http://dx.doi.org/10.1162/opmi_a_00058))。Carcassi, Wang, Cummins & Franke (2026) 把 QUD 增强的论证 RSA 列为下一步 ([eScholarship](https://escholarship.org/uc/item/2bq1d71z))。Tsvilodub, Carcassi & Franke (2026) 指出，形式语用模型必须明确交代备选集 ([arXiv 2607.18443](https://arxiv.org/abs/2607.18443))，而 bare、ja、bekanntlich 这组真值条件相同、只差 CG 地位的备选正是最干净的案例。LLM 只适合当附加模块，例如由 LLM 生成备选或提供基线，不宜作主框架，因为 Franke 本人明确怀疑 LLM 作为解释性认知模型的地位 ([Franke, Tsvilodub & Carcassi 2024](https://arxiv.org/abs/2406.09012))。多轮 CG 更新符合 problang 列出的待解问题 ([problang ch. 10](https://www.problang.org/chapters/10-summary.html))，但与 A1 偏好最小模型的立场有张力，宜留到期刊或后续工作。

方法论上，Franke 的入门教材把参数估计、模型比较和预测并列为三根支柱，并把 posterior predictive check 看作对单个模型的检验，与模型比较区分开 ([I2DA §17.8](https://michael-franke.github.io/intro-data-analysis/Chap-05-02-models-three-pillars.html); [I2DA §17.4](https://michael-franke.github.io/intro-data-analysis/bayesian-p-values-model-checking.html))。他也合著过只做定性验证、不做定量拟合的建模论文 ([Achimova, Franke & Butz 2025](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0323839))。所以一个定性的 SCiL 原型他可以接受，前提是：预测必须写成竞争模型之间相互对立的对比，必须展示在参数范围内的稳健性，必须交代以后连接滑块数据的链接函数。项目自己的负面结果，即旧 noisy-threshold 模型在 LOTO 中没有胜过 offset，也应该当作模型批评来呈现，而不是回避。

## 冗余难题是 SCiL 原型的最佳入口

### 四个有文献记载、且只靠 CG 加备选就能推出的观察

一个合格的入口观察应当满足四条：有文献记载；仅靠 CG 推理加备选就能推出；能区分 ja 与 bekanntlich；原型可以复现。按这四条筛选，结果如下。

| 观察 | 文献记载 | CG + 备选能推出 | 区分 ja/bek | 定位 |
|---|---|---|---|---|
| (a) 冗余难题：为什么要说或标记已共享的 p | 强 ([Kaufmann & Kaufmann 2012](https://journals.linguisticsociety.org/proceedings/index.php/SALT/article/view/2635); [Viesel 2015](https://platform.openjournals.nl/PAC/article/view/22343); [Döring 2016](https://edoc.hu-berlin.de/18452/20218)) | 是，与 Qing et al. 的 null utterance 逻辑同构 | 间接：两者都标示“非新信息”，都会引出目标推断 | **核心** |
| (h) bare 断言的反推：不加小品词说共享的 p，违反“听者新信息”要求 | 强 (K&K 2012) | 是，纯备选推理 | 是：bare、ja、bek 切分的 CG 状态不同 | **核心**，单一尺度表达不了 |
| (b) ja 用于听者不知道的 p：听者只能 accommodate，或用元层面的“Woher soll ich das wissen?”拒绝，普通的“Nein”只否定 p | 强（Döring 2016 例 41；Viesel） | 是 | 是：经由知识锚点 | **核心**，解释采纳上的不对称 |
| (e) ja 受 QUD 约束的不适切：不能作 wh 问句的答句、不能报突发新闻、不能用于纠正 | 强 ([Zimmermann 2011](https://www.ling.uni-potsdam.de/~zimmermann/papers/MZ2011-Particles-HSK.pdf)) | 是，与 Qing et al. 的“间接答句古怪”预测同类 | bek 未检验 | 次要展示 |
| (c) ja 偏好出现在支持或论证单位中 | 强（[Döring & Repp 2019](https://doi.org/10.1515/9783110623093-002)；Seemann & Scheffler 2025） | 需要 argstr 一类的论证效用 | **弱**：DWDS 中 bekanntlich 也作 deshalb 的理由出现 ([DWDS](https://www.dwds.de/wb/bekanntlich)) | 只作为加入论证项的动机 |
| (d) bekanntlich 可否认、ja 不可否认 | **无文献** | 是 | 是，但属假设 | CogSci 要检验的预测 |
| (f) 经由 accommodation 的说服效应 | 只有一般预设触发语的研究 ([Thoma et al. 2023](https://doi.org/10.1017/S0142716423000292)) | 需要采纳链接 | 间接 | 动机，留给实验 |

**推荐的 SCiL 入口组合是 (a)、(h)、(b) 作核心，(e) 作“模型能推出适切性”的展示，再加上项目自己的数据作为经验钩子。**这些数据来自 80 名被试、8 个 topic 的理解实验，主要有三点。第一，推断目标上 bekanntlich − ja 整体为 **−0.6 [−4.0, 2.7]**，二者相对 soviel ich weiß 的优势在 7 到 13 分之间。第二，采纳上 bekanntlich − ja 整体为 **−5.8 [−10.9, −0.9]**，8 折留一 topic 检验中全部为负。第三，这一差异集中在低语用争议这一点，去掉 klimawandel 一个 topic 后就不成立了 ([marker_contrast_loto.csv](../analysis/comprehension_exp/data/marker_contrast_loto.csv))。旧模型的情况是：推断目标的 LOTO RMSE 中，marker-only 基线为 4.49，enhanced noisy-threshold 模型为 4.87 ([rsa_loto_summary.csv](../analysis/comprehension_exp/data/rsa_loto_summary.csv))，也就是说旧模型在样本外没有给 offset 增加任何东西。

(c) 不宜作为 ja 与 bekanntlich 的区分点。“只有 ja 具有关系性”的说法至少被一个 DWDS 例句反驳：其中 bekanntlich 小句充当 deshalb 结论的理由。二者的差别应放在知识锚点和 at-issue 地位上，而不是放在“是否用于论证”上。另一点是，Karmarkar & Tormala (2010) 的专业性与确定性交互在一项高功效的注册报告复制（N = 1018）中没有得到支持，复制结果支持的是一般的“自信启发式” ([Løhre et al. 2024](https://doi.org/10.1016/j.jesp.2024.104619))。因此 bekanntlich 的采纳折扣不能简单归因于“显性确定性会适得其反”，更合理的解释是：社群锚点可以被听者用自己的知识核查，而且共识主张是公开、可协商的。

### 研究空白：还没有模型把“关于 CG 的约定内容”当作研究对象

现有的 CG-RSA，无论是 Qing et al. (2016)、Warstadt (2022) ([PAC](https://platform.openjournals.nl/PAC/article/view/21758))、Scontras & Tonhauser (2025)，还是 He & Kaiser (2025) ([CogSci 47](https://escholarship.org/uc/item/8pn150pf))，都是从有真值条件内容的表达式（stop、know、属种名词）推出说话人假定了什么 CG，而且都不表示说话人的目标。目标和偏向推断模型，如 Yoon et al. (2020) ([Open Mind](https://pmc.ncbi.nlm.nih.gov/articles/PMC7672308/))、Barnett et al. (2022) ([Open Mind](https://pmc.ncbi.nlm.nih.gov/articles/PMC9692057/))、Fang et al. (2026) ([eScholarship](https://escholarship.org/uc/item/5804m2tm)) 和 Carcassi et al. (2026)，则没有 CG 变量。Grove & White 的 Probabilistic Dynamic Semantics 提供了带 common ground 和 QUD 的组合式框架，可以编译成 Stan ([lingbuzz/008478](https://lingbuzz.net/lingbuzz/008478); [pds](https://github.com/probabilistic-dynamic-semantics/pds))，但它的应用是事实性推断和程度形容词。Qing & Cohn-Gordon (2019) 在 RSA 中实现了 use-conditional meaning，用的却是社会意义 ([SuB 23](https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/view/610))。Kroll & Roberts (2019) 表明，无争议标记以谁为锚点是一个词汇参数 ([SuB 23](https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/view/597))，但还没有模型区分“二元组已知”和“社群已知”。研究笔记的检索中也没有发现任何德语情态小品词的 RSA 或 Bayesian 模型。因此 SCiL 稿可以主张的空白是：**还没有模型把约定内容本身就是关于“什么已被共享、被谁共享”的 CG 管理标记当作对象，也还没有模型解释说话人为什么要把已共享的信息标记出来。**原型的贡献是把世界、说话人假定的 CG 地位和说话人目标放进同一个联合推断，从而定性地推出上述四个观察，以及“目标相同、采纳不同”的分离。单一强度尺度推不出这些。

### 最小原型规格

每个话语都以推荐“Du solltest A.”结尾。**null utterance 指不提 p、只给推荐。**它与 Qing et al. 中“什么都不说”的 null 不同，但功能相同：提供一个基线，用来计算“提到 p”的信息价值。

| 话语 u | at-issue 内容 | 次级内容与实现方式 | 成本 |
|---|---|---|---|
| null | ⊤（只有推荐 A） | 无 | 0 |
| bare p | p | 预备条件：S 认为 H 不知道 p（软约束；K&K 的听者新信息要求） | 低 |
| ja p | p | 对说话人状态的 felicity filter，不能被直接否认。原型应比较两个变体：Kratzer 式弱条件（S 不排除 H 已知 p）和 Gutzmann/Döring 式强条件（S 相信 p 已共享或当场可验证） | 低 |
| bekanntlich p | p ∧ Known_G(p) | Known_G(p) 作为第二个可否认的命题，听者用自己或 H 的知识核查 | 较高：DWDS 中约每百万词 14 次，ja 约 592 次（后者含应答词）([DWDS API](https://www.dwds.de/api/frequency/?q=bekanntlich); [DWDS API ja](https://www.dwds.de/api/frequency/?q=ja)) |
| soviel ich weiß p | p，承诺减弱 | 说话人证据有限，类比 wohl | 中 |
| doch p / wie wir wissen p（可选） | p | doch 要求存在被激活的相反观点；wie wir wissen 是显性但锚定在二元组 | — |

潜变量都取离散值，因为 Grove & White 在事实性投射数据上发现离散混合模型优于渐变模型 ([lingbuzz/007450](https://lingbuzz.net/lingbuzz/007450))，Fang et al. 也使用离散的说话人类型。具体包括：p ∈ {T, F}；说话人假定的 CG 地位 C_S ∈ {二元组共享, 社群已知但 H 未必知道, 私有或新}；社群知识 k_G；目标 γ ∈ {inform, argue-for-A}；说话人类型 r ∈ {合作, 策略}，其中策略型说话人可以忽略 felicity filter，对应 Döring 记录的“操纵性用法”。H 是否真的知道 p（k_H）在第三人称实验中由语境操纵，对听者来说是可观察的。说话人和听者写成：

$$
S_1(u \mid p, C_S, \gamma, r) \propto \mathrm{fel}_r(u, C_S)\cdot\exp\Big(\alpha\big[\,U_{\mathrm{inf}}(u; C_S) + \mathbb{1}[\gamma=\mathrm{argue}]\,w\,U_{\mathrm{arg}}(u) - c(u)\,\big]\Big)
$$

$$
L_1(p, C_S, k_G, \gamma, r \mid u, k_H) \propto S_1(u \mid p, C_S, \gamma, r)\,P(p)\,P(C_S \mid k_H)\,P(k_G \mid k_H)\,P(\gamma)\,P(r)
$$

U_inf 是 u 相对于 S 假定 H 已有的信息所带来的信息增益；当 C_S 为二元组共享时，任何形式的 p 带来的 U_inf 都接近 0。U_arg 是把 p 作为理由激活后对 A 的支持增量，其依据是 Döring 的 Table 模型：ja 把在 CG 中、但不显著的 p 重新放上桌面。U_arg 也可以替换为 Carcassi et al. (2026) 比较过的 maximin 或 model-free argstr。采纳不直接读成后验，而是按 Anderson (2021) 区分“接受进 CG”和“私人信念”的思路，写成从先验出发的一次更新：μ_adopt = π + ρ · P_L1(r = 合作 | u, k_H) · (E_L1[A | u] − π)。SCiL 阶段用 memo（可编译成 JAX）或 WebPPL 做枚举就够了 ([memo](https://github.com/kach/memo))，PDS 可以作为组合式替代方案引用。

### 单一强度尺度和 per-marker offset 都推不出的定性预测

两个对照模型的弱点不同，需要分开说。单一强度尺度（soviel ich weiß < ja < bekanntlich）是一个结构性的错误模型：它在每个因变量上都给出同一个排序，里面没有 bare 或 null 的位置，也没有 k_H 这样的语境项。per-marker offset 则是饱和的描述模型：样本内什么都能拟合，但对新条件（null、bare、新语境、新 topic）没有任何预测；要表达 marker × 语境的交互，只能为每个格添加自由参数，而这些参数迁移不到新 topic 上。因此，原型对 offset 的优势必须体现在三处：符号由模型决定的交互、跨因变量的耦合，以及零参数的留出预测。下表中的预测都由上面的规格推出，**尚未模拟**。SCiL 稿必须在 α、CG 先验和 ρ 的取值范围内扫描，并明确报告哪些预测的符号与参数无关。

| 预测 | CG-RSA 原型 | 单一尺度 | per-marker offset |
|---|---|---|---|
| P1 冗余 → 目标：共享语境下，任何形式的 p 都比 null 推高目标推断；ja ≈ bek | 二者都把 p 标成非新信息，U_inf ≈ 0，只能用 argue 来解释 | bek ≥ ja | 样本内可拟合，但无法外推到 null |
| P2 bare 的反推：共享语境中 bare 不适切，推高“S 不认为 H 知道 p”或目标推断 | 由 bare 的预备条件推出 | 无 bare 的位置 | 无预测 |
| P3 k_H × marker：ja/bek 相对 bare 的目标增量在“新”语境中大于“共享”语境 | 新语境下把 p 说成已知，需要用“S 误判”或“S 策略性”来解释；bare 在新语境中有信息价值 | 没有语境项，符号不变 | 需要额外自由参数，且不能迁移 |
| P4 双滑块交叉：二元组 CG 上 ja > bek ≥ bare，社群 CG 上 bek > ja > bare | 两种锚点切分不同的 C_S | 两个滑块同序 | 只能事后拟合 |
| P5 锚点不对称：H 不知道 p 时，bek 引出更多“夸大”推断，信任与采纳下降，ja 下降较少 | 在 Kratzer 式弱 ja 条件下成立；在强条件下取决于先验，这本身就是一个经验上可区分的语义选择 | 与目标同序 | 无预测 |
| P6 反驳类型：ja → “Woher soll ich das wissen?”；bek → “So bekannt ist das nicht”；bare → “Nein” | filter 与可否认命题的区别 | 无 | 无 |
| P7（可选）QUD 约束：ja 作 wh 答句不适切，bek 不受此限 | 开放的 QUD 与 ja 的 filter 冲突 | 强度不改变适切性 | 无 |

P1 和 P5 合起来，正好推出项目已观察到的“目标相同、采纳 bek < ja 且为主效应”，而且不需要借助语用争议。这与 LOTO 修正后的结果一致：差异是 marker 主效应，不是与争议的交互。

## CogSci 实验：2×4 第三人称设计加 null，约 850 英镑

### 设计 A 是最小而干净的听者检验

确认性实验采用 Tonhauser 等人“偷听对话”式的第三人称框架。他们用“说话人是否确定”这一诊断直接测说话人的承诺，并且在开头的单独区块中测先验 ([Tonhauser, Beaver & Degen 2018](https://alpslab.stanford.edu/papers/2018TonhauserBeaverEtAl.pdf); [Degen & Tonhauser 2025](https://doi.org/10.5070/G6011.20798))。改成 CG 问题后，可以直接读出原型中 L1 对 C_S 的后验。至今还没有任何实验用“说话人信念”或拒绝类诊断测过德语共识标记。

| 要素 | 设定 |
|---|---|
| 框架 | 说话人 Anna 对听者 Ben 说话，话题 t 包含前提 p 和推荐 A |
| 因素 1：k_H（语境句） | 共享：“Anna und Ben haben gestern gemeinsam gelesen, dass p.”；新：“Ben hat von diesem Thema noch nie etwas gehört.” 预算允许时加第三水平“社群已知但 Ben 不知道”（3 × 4 设计） |
| 因素 2：话语 | null：“Du solltest A.”；bare：“p. Du solltest A.”；ja：“p [ja]. Du solltest A.”；bekanntlich：“Bekanntlich p. Du solltest A.” |
| 因变量（0–100 滑块，每试次不超过 4 个） | 二元组 CG：“Geht Anna davon aus, dass Ben schon weiß, dass p?”；社群 CG：“… dass p allgemein bekannt ist?”；目标：“Wie sehr will Anna, dass Ben A tut?”；第三人称采纳：“Wie wahrscheinlich ist es, dass Ben A tut?” null 条件不问两个 CG 问题 |
| 条目 | 24 个 topic：现有 8 个加 16 个新 topic，后者对 P(p) 和争议度做 norming |
| 分配 | 8 个条件按 Latin square 分配；每人 16 个关键试次（每格 2 个）加 4 个控制试次，约 12–15 分钟，评分总数控制在 Thoma et al. 报告的约 100 个动机上限以内 ([Thoma et al. 2023](https://madoc.bib.uni-mannheim.de/64687/1/presuppositions-are-more-persuasive-than-assertions-if-addressees-accommodate-them-experimental-evidence-for-philosophical-reasoning.pdf)) |

soviel ich weiß 不放进设计 A：加上它就成了 2 × 5，每人需要 20 个关键试次，评分数会逼近 100 的上限。而且 null 和 bare 本来就是比 soviel ich weiß 更干净的基线。soviel ich weiß 放到产出实验和期刊阶段。

### 测量与潜变量一一对应

| 潜变量 | 测量 | 先例 |
|---|---|---|
| C_S（二元组） | “Geht Anna davon aus, dass Ben schon weiß, dass p?” | Tonhauser et al. 的说话人信念格式 |
| C_S（社群）/ 感知共识 | “… dass p allgemein bekannt ist?”；设计 B 中改为“Wie viel Prozent der Menschen in Deutschland wissen, dass p?” | [van der Linden et al. 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4340922) 的 0–100% 估计 |
| γ（目标） | “Wie sehr will Anna, dass Ben A tut?” | 项目原有的目标滑块；[Yoon et al. 2016](https://escholarship.org/uc/item/6dm139m8) |
| r（信任） | 两个题项：可信与能干（设计 B） | [McCroskey & Teven](https://www.jamescmccroskey.com/measures/source_credibility.htm) 的简版；Thoma 的可信度题项 |
| 采纳 | 第三人称（设计 A）；第二人称前后测（设计 B） | Tonhauser et al. 的间接蕴涵判断；[Barnett et al. 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9692057/) |

滑块数据用 beta 或 ordered beta 似然。Degen & Tonhauser (2025) 用 ELPD 比较后选择了普通 beta 而不是 ZOIB ([Glossa Psycholinguistics](https://doi.org/10.5070/G6011.20798))；ordered beta 能处理恰好为 0 或 1 的值 ([Kubinec 2023](https://www.cambridge.org/core/journals/political-analysis/article/ordered-beta-regression-a-parsimonious-wellfitting-model-for-continuous-data-with-lower-and-upper-bounds/89F4141DA16D4FC217809B5EB45EEE83))。**RSA 与所有基线必须共用同一个链接层**，否则噪声参数会吸收失配。Pilot 中要特别检查 CG 滑块是否过平：Degen & Goodman (2014) 发现最“自然”的解释滑块对语境不敏感，而产出式的概率滑块敏感 ([Degen & Goodman 2014](https://escholarship.org/uc/item/97t2w1f3))。如果 pilot 中滑块过平，就改用“Was würde Anna am ehesten sagen?”这类产出式测量。

### N、功效与成本

用项目理解数据的方差成分（采纳：被试 SD 15.4，topic SD 4.9，残差约 19.1；[analysis_data.csv](../analysis/comprehension_exp/data/analysis_data.csv)）做粗略模拟（研究笔记中的模拟脚本，未入库）。设定为每人 16 个试次、24 个 topic，配对 z 检验，未用 brms。结果是：**5 分的 ja − bekanntlich 主效应在 N = 120 时功效约 .96；5 分的 marker × k_H 交互在 N = 160、240、320、400 时功效分别约为 .65、.82、.89、.96；8 分的交互在 N = 160 时已达约 .97。**预注册前应改用 brms/ordered beta 重做模拟，并纳入 CG 滑块；CG 滑块上的效应很可能更大。成本方面，Prolific 对学术用户收取 33.3% 的平台费，推荐时薪为 9 英镑，增值税只计在平台费上 ([Prolific pricing](https://researcher-help.prolific.com/en/articles/445239-what-is-your-pricing))。15 分钟 × 240 人的费用约为 720 英镑，加上平台费的增值税和 10–15% 的超额招募，**约 850 英镑**。项目 2026 年 3 月的三次 Prolific 招募（N = 102、80、80）各自在 3–5 小时内完成 ([norming_exp.csv](../data/norming_exp.csv); [production_exp.csv](../data/production_exp.csv); [comprehension_exp.csv](../data/comprehension_exp.csv))，按这个速度，主实验约一天就能收完；但那几项研究的中位时长只有约 1.4–5 分钟，240 人、15 分钟的规模能否同样快尚未验证。

### 预注册的预测与两个可选实验

设计 A 的确认性预测是上表中的 P2、P3、P4，外加对采纳主效应的复制（bek 比 ja 低约 5 分，作为预注册的次要假设）。null 提供基线，用来检验 P1 和一个相关推论：给出理由会推高目标推断，主要是在理由冗余的时候。这里需要注意 Pulapura et al. (2026) 的发现，多余的理由会降低推断出的先验，但并不可靠地降低后验 ([SemDial 2026](https://pragmatics.ppls.ed.ac.uk/~hannah/papers/PulapuraRohdeLassiterLai.semdial.2026.pdf))。预注册应分成两部分：一部分是确认性的 brms 对比（参与者和 topic 随机效应，取能收敛的最大斜率结构）；另一部分是原型对各因变量给出的符号预测。

如果预算还有余地，可以加两个小实验。**A2** 是一个强迫选择的拒绝任务，约 80 人、6 分钟，格式仿照 Syrett & Koev (2015) 在直接拒绝与“Hey, wait a minute”之间的选择 ([Syrett & Koev 2015](https://sites.rutgers.edu/kristen-syrett/wp-content/uploads/sites/40/2018/09/Syrett-Koev_experimental-appositives_15.pdf))。选项为“Ja, stimmt”“Nein, das stimmt nicht”“Moment mal, woher soll Ben das wissen?”“Moment mal, so bekannt ist das nicht”，用来检验 P6。这会是 bekanntlich at-issue 地位的第一个实验证据。**设计 C** 是带 null 选项的产出实验，约 120 人、8 分钟、约 200 英镑。被试扮演 Anna，在告知或说服目标下，面对三种 CG 状态（与 Ben 共享、社群已知但 Ben 不知道、只有自己知道），从 {只给推荐, p, p ja, bekanntlich p, soviel ich weiß p} 中做强迫选择，或给五个归一化的概率滑块。预测是：共享时选 ja 或 null，社群已知时选 bekanntlich，私有时选 bare，说服目标会在 p 并未共享时增加带标记的形式。研究笔记没有找到任何产出实验同时提供“不说”选项与带标记、不带标记的断言，所以这个设计本身就有新意。拿设计 C 与设计 A 对比，还能直接检验旧数据中暗示的现象：听者把标记读得比说话人实际使用时更具策略性。旧数据中，由产出反演得到的目标后验只差约 6 分，而理解端的目标增量是 11–12 分。设计 A 与 C 合计约 1,050 英镑。**设计 B**（第二人称说服，前后测采纳，信任和事后的“我早就知道 p”）的效应更小、噪声更大，并且依赖先验，宜留给期刊。它的一个新颖预测是：bekanntlich 会提高被试事后自报“早已知道 p”的比例，这是 accommodation 了 Known_G 的可测量痕迹。为了不破坏 k_H 操纵，关于 p 的知识必须在实验**之后**测量；topic 层面的 p 先验则交给单独的 norming 组。

## 期刊稿 2027 年底投出，出版在 2028 年

“2027 年完成期刊”只有在“投稿”的意义上现实。最接近的两个先例都隔了好几年。Yoon et al. 从 2016、2017 年的两篇 CogSci 论文走到 2020 年的 Open Mind，期刊版合并了两条线，并与删减目标的模型做了比较 ([Open Mind 2020](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7672308/))。Herbstritt & Franke 从 2016 年的 CogSci 论文走到 2019 年的 *Cognition*，期刊版在原有的说话人模型和数据之上加入了复杂概率表达式和组合式阈值语义 ([Tübingen repository](https://publikationen.uni-tuebingen.de/xmlui/handle/10900/99386))。研究笔记没有找到任何 RSA 论文从 SCiL 走到期刊的先例，Schlotterbeck & Wang (2023) 至今也只有会议版 ([Tübingen repository](https://publikationen.uni-tuebingen.de/xmlui/handle/10900/147020))。

| 期刊 | 适配理由 | 注意事项 |
|---|---|---|
| **Open Mind**（首选） | 自 2022 年 10 月起为 diamond OA，不收 APC ([MIT Libraries](https://libraries.mit.edu/news/?p=33604))；发表过 Yoon et al. 2020、Degen & Tonhauser 2021、Barnett et al. 2022、Warstadt, Agha & Franke 2026 | 先发表政策未核实 |
| Cognitive Science | 读者面广；Wiley 的 DEAL 协议 2024–2028 年续签，混合期刊的 OA 费由参与机构集中支付 ([UB Freiburg](https://www.ub.uni-freiburg.de/en/about-us/latest-news/continuation-of-the-deal-agreements-with-wiley-and-springer-nature-new-deal-agreement-with-elsevier)) | 需向 UB Tübingen 确认参与 DEAL |
| Glossa Psycholinguistics | OA，只有在有专款时才请作者付 500 美元 APC；明确欢迎计算建模 | 把同行评审会议论文集算作先发表：如果 SCiL 投完整稿，需要在 cover letter 中说明 |
| Semantics & Pragmatics | 2021–2026 年持续发表 RSA 论文，例如 [sp.19.7](https://doi.org/10.3765/sp.19.7)；正文上限 17,000 词 | 要求对理论发展有明确意义，适合理论比重高的版本 |
| Cognition 或 Language | Franke 组的先例：Herbstritt & Franke 2019；[Franke & Bergen 2020](https://doi.org/10.1353/lan.2020.0034) | — |

期刊稿要远超学会建议的 30% 增量。参照上面两个先例，它至少需要以下几项。第一，在 CogSci 的设计 A 之外，再加设计 B 和设计 C，让理解与产出来自相同条目；条件允许时来自同一批被试，以避免 Cremers et al. 式的跨任务不一致 ([Cremers et al.](https://arxiv.org/abs/2202.07023))。第二，做定量的 Bayesian 数据分析：在共用链接层的前提下，把 CG-RSA 与 per-marker offset、单一尺度，以及去掉目标、锚点或 null 的删减模型进行比较；以 24 折 topic 层面的 LOTO elpd 为主要指标，bridge sampling 得到的 Bayes factor 为次要指标。第三，至少做一个**零参数留出预测**，例如只用 bare 和 ja 条件拟合，然后预测 bekanntlich；或者用共享语境拟合，再预测新语境。Bohn et al. 用这种预注册的组合预测解释了 79% 的方差 ([Bohn et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8373611))。第四，在拟定设计上做参数恢复模拟。第五，参照 Franke & Degen (2016) 的个体层面分析 ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4858259/))，用混合权重 λ 估计有多少被试在做这种推理。第六，写一节理论讨论，对比 use-conditional、Table 模型和关系性三种 ja 分析，并讨论 bekanntlich 的 at-issue 地位，最后落到 A1 的问题上：听者是否区分 CG 信息的来源与地位。

## 风险与第一次会面要带去的东西

最大的风险在合作层面。A1 的 at-issue/not-at-issue 工作和 B1 的小品词实验都在同一个 CRC 内进行，如果不事先划清界限，可能出现重复劳动或抢先发表。其次是效应量：采纳差异只有约 5 分，Fang et al. (2026) 等研究也显示听者对说话人偏向的敏感度很低。因此**采纳只能作为预注册的复制目标，主战场应是 CG 推断和目标推断**。第三是 LE2026 摘要的说法：摘要用“pragmatic reactance”解释采纳上的分离，并说听者在语境支持弱时会对共识标记打折 ([LE2026-abstract.tex](../writing/abstract/LE2026-abstract.tex))。LOTO 修正表明，差异局限于低争议这一点依赖 klimawandel 一个 topic，这个说法应在新系列中明确撤回或改写。第四是模型风险：凡是接触过数据的 CG-RSA 都高估了先验和语境效应。Scontras & Tonhauser 需要手设的假设集先验和 KL back-off；Warstadt 需要 α = 100，而且他自己承认这样的听者几乎可以 accommodate 任何内容。如果原型能产生任意模式，它就什么也解释不了，所以 **12 月 1 日的 go/no-go 必须以“预测符号在扫描下是否稳定”为准**。此外还有几项风险：bekanntlich 的 at-issue 地位没有文献依据，只能作为预测提出；书面情景中没有韵律，ja 可能不自然；Prolific 上德语母语者的被试池规模没有公开数字；两篇稿件的写作都压在 1 月，工作负荷很重。

第一次会面建议带以下材料。

| 带去的材料 | 目的 |
|---|---|
| 一页纸的 pitch：标题草案（如“Why say what we already know? A common-ground RSA model of German ja and bekanntlich”）、三句话的研究空白、与 A1“来源与地位”问题的对应 | 让 Franke 在 CRC 框架内看清这个项目的位置 |
| 一个能运行的玩具原型（memo/WebPPL）：五个话语、四个潜变量，展示 P1、P3、P5 在 α 和 CG 先验扫描下的符号 | 满足他“对立的定性预测加稳健性”的标准 |
| 现有数据的诚实摘要：目标 bek − ja ≈ 0；采纳 −5.8 [−10.9, −0.9]，8 折全部为负；局限于低争议的结论不稳；旧模型在 LOTO 中不胜 offset | 主动修正 LE2026 的叙事，把负面结果作为模型批评 |
| 本报告第一节的投稿时间表与备选路线表，特别是方案甲与方案乙的取舍 | 让他决定是要 SCiL 完整稿，还是尽量减少期刊摩擦 |
| 设计 A 的一页草案、功效模拟和约 1,050 英镑的预算 | 讨论经费来源，以及是否需要新的伦理审批 |
| 需要他回答的问题：Rüeck 和 Snider 的 at-issue 工作进展到哪里；是否邀请 Snider 或 Rüeck、B1 成员参与；Yuhan Guo 的角色；首选哪本期刊；是否在 B1 的 2027 工作坊报告 | 事先消除重叠和作者署名方面的风险 |

会面前还有四件几乎不花成本的事可以先做：在 DWDS 或 DeReKo 中统计“ja bekanntlich”和“bekanntlich ja”的共现次数（研究笔记没有找到任何计数）；查 Müller (2022) 是否讨论过 bekanntlich 的可协商性 ([De Gruyter](https://www.degruyterbrill.com/document/doi/10.1515/9783110751956/html))；用 Prolific 的 audience checker 查看德语母语者被试池的规模；向 UB Tübingen 确认 DEAL 的覆盖范围。

## 结论

这次梳理带来的主要认识变化是：**会议顺序本身无关紧要，要紧的是两篇稿子的分工。**SCiL 和 CogSci 在 2027 年几乎同时截稿，所以“原型 → 证据 → 期刊”实际上只能是“模型稿与实验稿在同一季并投，期刊稿在年底合成”。这样做的好处是，SCiL 稿会迫使预测在实验之前就写死，正好可以作为 CogSci 预注册的依据。这比按原计划先拿到 SCiL 审稿意见再设计实验更严格，也更符合 Franke 对模型检验的要求。

第二个认识是，入口不该是“ja 和 bekanntlich 哪个更强”，而应是“为什么要把已知的东西再说一遍”。从冗余难题出发，项目已有的稳健发现，即两个标记同样推高目标、但 bekanntlich 采纳更低，就从一个需要特设的现象变成了 CG 推理的自然推论。null utterance 也因此从一个额外的实验条件变成了理论上必需的基线。这种表述还让项目直接回答 A1 的“来源与地位”问题，在 CRC 1718 中占据 B1 尚未覆盖的建模位置。决定整个系列能否成立的，是 12 月 1 日那次检验：原型的定性预测能否在不靠手调先验的情况下保持符号稳定。
