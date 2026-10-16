# RSA 重建有搞头，但得先换实验

> **更正（2026-10-16）**：正文对"只有 ja 提高采纳"稳健性的判断，部分依据是一个没有被试效应的粗略 OLS，低估了 ja 与 bekanntlich 的采纳差异。按确认性模型做的留一 topic 检验表明：整体差异稳健，但"差异集中在低语用争议"这一点不稳。详见文末"更正"一节。总体结论（先换实验、再换模型）不变。

结论要分两半说。**如果目标是在现有 80 人、640 个关键试次的数据上推倒重来，换成带显式备选和语用推理的 common-ground RSA（下称 CG-RSA），并指望它在 leave-one-topic-out（LOTO）中击败 per-marker offset，那基本没有搞头。如果把 RSA 重建当作下一轮实验的理论骨架，和新设计一起做，就有搞头，而且这是本项目理论回报最高的方向。** 前一半的问题主要出在设计上，而不在 RSA 本身。理解实验里听者只看到 topic、语用争议语境和 marker，没有 bare 断言作锚点；marker 由产出模型分配，没有和 topic 交叉；pc_prag 对推断目标又没有可靠效应。RSA 唯一能比 offset 多说的是 marker × 语境交互，而这类交互恰好没有被识别出来。更要紧的是，要被解释的核心现象本身不稳。在 topic 固定效应下，ja 相对 bekanntlich 的采纳优势只有约 3 分，且不显著；去掉 klimawandel 这一个 topic，低 pc_prag 下的差值甚至翻号。文献同样不乐观：Qing, Goodman & Lassiter (2016)、Warstadt (2022) 和 Anderson (2021) 都没有拟合任何数据；拟合过数据的 CG-RSA 都高估了先验和语境效应；研究笔记中也没有找到哪篇 RSA 论文用 LOO/LOGO 与饱和基线做过比较。后一半之所以成立，是因为语义学文献明确否定了 soviel ich weiß < ja < bekanntlich 这条单一效用尺度。三个标记在承诺强度、知识锚点、at-issue 地位和关系性成分四个维度上各不相同，由此能推出 offset 模型给不出、而且可证伪的交互预测。要让 RSA 真有机会赢，新实验至少需要五样东西：bare 条件和完全交叉的分配；逐人测量的先验，包括 p 的可信度、共识先验、事前采纳和听者是否已知 p；对 CG 状态、说话人可靠性和"p 是否构成行动理由"的操纵；信任测量；24–40 个 topic，外加预注册的零参数留出预测。

## 现有设计封死了 RSA 唯一能胜出的地方

先看理解实验里听者实际看到了什么。每个 topic 有四个"条件"，其中的目标强度标签（g_implied）只用来决定该格显示哪个 marker，并不出现在刺激中。在同一 topic、同一 pc_prag 下，语境句、目标句、推荐行动和两个问题的文本完全相同，唯一可能变化的是 marker。marker 按产出模型的后验预测分配，再经过平衡优化。结果是 32 个"格"只对应 **28 个不同的刺激**，并且分成两个互不重叠的区块。ja 与 bekanntlich 的直接对比只出现在 digitalisierung、klimawandel、sport 三个 topic 里；soviel ich weiß 只在另外五个 topic 中与其他标记同时出现。**"ja + 低争议"和"soviel ich weiß + 低争议"从未出现在同一个 topic 里**，整个设计中也没有 bare 断言 ([item_selection_writeup.md](../analysis/comprehension_exp/item_selection_writeup.md); [analysis_data.csv](../analysis/comprehension_exp/data/analysis_data.csv))。所以 categorical beta 模型报告的"低争议下 ja 相对 soviel ich weiß 的采纳优势 +13.6"完全是跨 topic 比较，靠 8 个 topic 的随机截距来识别。任何 marker × 语境交互都和 topic 区块缠在一起，而这类交互正是 RSA 唯一能比 offset 多说的内容。

在这样的设计下，听者模型可用的信息几乎只剩 marker 本身。确认性 ZOIB 模型中，pc_prag 对推断目标的主效应为 **0.019，95% CrI [−0.099, 0.137]**，它与 marker 强度的交互同样不可靠 ([comprehension_exp_result.md](../analysis/comprehension_exp/comprehension_exp_result.md))。因此，一旦加入 marker offset，Bayes 反演得到的 E[g | u, pc] 只剩一点由 pc 带来的调制，而这点调制迁移不到新 topic。enhanced 模型的 RSA 斜率在 **8 折中有 7 折为负**，留出 RMSE 为 4.87，比只有三个参数的 marker-only 模型（4.49）差。只用两个链接参数的 calibrated RSA 为 7.34，仅略好于常数模型的 7.63 ([rsa_loto_summary.csv](../analysis/comprehension_exp/data/rsa_loto_summary.csv))。calibrated 模型失败的直接原因是**压缩**：从产出拟合的说话人反演出来的目标后验，在各 marker 之间只落在约 47–53，而听者实际给出的评分在约 59–75 ([comprehension_exp_result.md](../analysis/comprehension_exp/comprehension_exp_result.md))。也就是说，听者把 marker 读得比说话人实际使用 marker 的方式更能说明目标。这和 Cremers, Wilcox & Spector (2023) 的跨任务结果是同一种结构：理解组的被试相对于产出组的行为并不是 Bayesian 听者，强行联合拟合只能得到不合理的参数，例如 −8.9 的负成本 ([Cremers et al. 2023](https://arxiv.org/abs/2202.07023))。这给任何重建都带来一个两难。如果听者内部的说话人模型绑定在实证产出拟合上，压缩问题会原样保留。如果给听者单独的 α 或单独的说话人模型来松开这种绑定，产出数据就不再约束理解预测，模型会退化成参数更多的 offset。Pan & Degen (2023) 用 60 个自由的产出概率反推说话人，再做 Bayes 反演，结构上走的就是这条退化路径，而他们的模型仍然系统性地高估了先验效应 ([Pan & Degen 2023](https://escholarship.org/uc/item/13h8r0pv))。

产出端也提供不了多少约束。去掉 marker 成本和阈值噪声后的七参数效用阈值模型，在 LOTO 中只比加性有序 probit 好**每个反应 0.0037 nats**，8 个 topic 中赢 6 个。完整模型的共享噪声参数与效用尺度在似然中完全混淆，最低阈值几乎不受数据约束，阈值的顺序和正成本也是参数化强加的 ([production_exp_result.md](../analysis/production_exp/production_exp_result.md))。一个重建的 RSA 说话人如果仍然只拟合这 640 个三选一的产出决策，而且备选中没有 bare，它能从数据里学到的东西不会比现在多多少。

采纳端的问题更根本。在新 topic 上，没有任何模型比训练均值预测得更好（RMSE 8.53）。klimawandel 一个 topic 就让所有模型的留出 RMSE 达到 15–20 ([comprehension_exp_result.md](../analysis/comprehension_exp/comprehension_exp_result.md))。采纳主要反映 topic 层面和个人层面的先验，而现有模型从来没有见过这些先验。更值得警惕的是"只有 ja 提高采纳"这个现象本身。为写这份报告，我对原始数据做了一个粗略检查：在 0–100 的原始分数上做 OLS 并加入 topic 固定效应，使 marker 效应只在 topic 内部识别。这个检查没有建模被试效应，不能替代确认性分析。结果显示，**推断目标的 marker 效应非常稳健**：相对 soviel ich weiß，ja 为 +12.4（SE 2.7），bekanntlich 为 +10.8（SE 2.6），去掉 klimawandel 后几乎不变。**采纳上 ja 相对 bekanntlich 的优势却只有 3.3（SE 2.6）**，去掉 klimawandel 后降到 1.6（SE 3.0）。在含交互项的版本中，低 pc_prag 下 ja − bekanntlich 的差值从 +5.6 变成 −5.9 ([analysis_data.csv](../analysis/comprehension_exp/data/analysis_data.csv))。下表列出 ja 与 bekanntlich 在同一 topic、同一争议水平下直接相遇的全部六个格。差值的符号来回翻转，正向优势主要来自一个 n = 18 的格，即 klimawandel 低争议下的 bekanntlich（均值 29.9）。

| topic | pc_prag | ja 采纳均值 (n) | bekanntlich 采纳均值 (n) | ja − bekanntlich |
|---|---|---|---|---|
| digitalisierung | 低 | 55.9 (18) | 63.8 (19) | −7.9 |
| digitalisierung | 高 | 64.4 (18) | 51.1 (25) | +13.3 |
| klimawandel | 低 | 60.5 (25) | 29.9 (18) | **+30.6** |
| klimawandel | 高 | 39.1 (19) | 51.7 (18) | −12.6 |
| sport | 低 | 65.9 (19) | 65.8 (18) | +0.1 |
| sport | 高 | 63.3 (25) | 52.5 (18) | +10.8 |

categorical beta 模型报告，低争议下 bekanntlich − ja = −8.79，P(<0) = 0.986。这个估计是在 topic 随机截距下跨区块得到的，和上表的格内比较并不矛盾。但两者放在一起说明，**这个 dissociation 目前只是一个由少数格驱动、与 topic 区块混淆的模式，还算不上可靠的待解释现象**。围绕它设计一整套 RSA 机制，风险很高。

## CG-RSA 文献还没有在样本外赢过饱和基线

被点名的两个模板本身都没有经过数据检验。在 Qing, Goodman & Lassiter (2016) 中，pragmatic listener 联合推断世界状态 w 和说话人假定的 context set C，即 L(w, C | u, Q) ∝ Pr(w)·Pr(C)·S(u | w, C, Q)。语义是普通的真值条件集合；QUD 作为已知参数给定，并不被推断。投射只有在两个额外成分同时存在时才会出现。一是手工构造的 CG 先验：每条"自然观察"以 .4 的概率进入 CG，再加 5% 的噪声。二是非最大的 QUD。用均匀的 C 先验得不到投射。论文没有拟合任何数据，也没有公开代码 ([Qing et al. 2016](https://cocolab.stanford.edu/papers/QingGoodmanLassiter2016-Cogsci.pdf))。Anderson (2021) 把 CG 表示为世界上的一个分布，用它替换 RSA 的世界先验，并把 CG 的更新与参与者私人信念的更新分开；后者按学习率打折，演示中取 0.2，"怀疑型听者"取 0.05。全部内容是四个世界上的模拟，没有人类数据，也没有定量评估 ([Anderson 2021](https://aclanthology.org/2021.scil-1.22.pdf))。Warstadt (2022) 把 accommodation 看作对话语效用的合理化，需要 **α = 100** 才能得到预期的推断。作者自己也承认，这种听者几乎可以去 accommodate 任何能提高话语效用的内容。该文同样没有数据 ([Warstadt 2022](https://easychair.org/publications/preprint/WZwz8))。

真正接触过数据的 CG-RSA 都碰到了同一个问题。Scontras & Tonhauser (2025) 在两个实验（N = 873 和 327）中定性复现了 know > think、先验效应和 QUD 效应，但模型里的先验效应和 QUD 效应都比数据强，对简单断言的预测也过于确定。他们的修补手段包括 KL 散度式的 back-off、一个手工加权的九个假设集先验，以及把 α 从 10 改成 4；全文没有正式的参数估计，也没有拟合统计量 ([Scontras & Tonhauser 2025](https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/download/1286/1239/2114))。Degen & Tonhauser (2025) 的综述结论是，**包括 RSA 在内，目前没有任何投射分析能同时捕捉先验效应、at-issueness 效应和逐谓词差异** ([Degen & Tonhauser 2025](https://doi.org/10.5070/G6011.20798))。整个领域应对失配的办法是增加灵活成分，而这恰好会削弱 RSA 胜过 offset 所依赖的跨条件约束。

更一般的 RSA 记录也指向同一个方向。Sikos et al. (2021) 发现 literal listener 和 RSA 一样好，甚至更好（全部数据 r = .89 对 .87）。均匀先验的 RSA 在语用条件下 r = −0.21，说明拟合主要来自先验，而不是递归推理 ([Sikos et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC7968720/))。Franke & Degen (2016) 在个体层面发现只有 **13.9%** 的听者是 Gricean R2，30.1% 是字面听者；而同质模型在聚合层面仍有 r = .997 ([Franke & Degen 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC4858259/))。与本项目最接近的两项新研究也很克制。Fang et al. (2026) 中，即使提醒听者说话人可能有偏，他们对 underinformativity 的敏感度依然很低：说话人类型推断的最佳 α 落到 0.10–0.29，偏向"信息型说话人"的 truth-default 类型先验 [.25, .50, .25] 拟合得更好 ([Fang et al. 2026](https://escholarship.org/uc/item/5804m2tm))。Pulapura et al. (2026) 发现，对低风险行动给出多余的理由会降低推断出的先验，但没有可信地降低后验，也就是说强 backfire 预测没有得到证实 ([Pulapura et al. 2026](https://pragmatics.ppls.ed.ac.uk/~hannah/papers/PulapuraRohdeLassiterLai.semdial.2026.pdf))。此外，研究笔记做过一次针对性检索（并不穷尽），没有找到任何报告 LOO、elpd 或 leave-one-item-out 交叉验证的 RSA 应用。主流做法是样本内的 Bayes factor、AIC 或相关系数 ([Scontras, Tessler & Franke 2021](https://arxiv.org/abs/2105.09867))。标志性的"RSA 胜出"多半是相对于删减版 RSA 而言，例如 Yoon et al. (2020) 对比的是目标子集模型 ([Yoon et al. 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7672308/))，而不是逐条件 offset 这类饱和统计基线。因此，本项目的 LOTO 标准已经比文献中几乎所有评估都严格。在这个标准下得到"RSA 项没有增益"是预期之内的结果，不是本项目独有的失败。

不过成功案例确实存在，而且有共同的配方。最接近本项目"推断目标强度"这一因变量的是 Yoon et al. (2016) 的目标推断实验。其中 L1 联合推断状态和连续的目标权重，P_L1(s, β̂ | w) ∝ P_S1(w | s, β̂)·P(s)·P(β̂)；被试在滑块上评定说话人的目标是诚实、友善还是刻薄的可能性，模型对完整反应分布的拟合达到 **r² = 0.82** ([Yoon et al. 2016](https://escholarship.org/uc/item/6dm139m8))。Bohn et al. (2021) 先在两个实验里分别测量各个信息来源，再对组合条件做预注册的零参数预测，解释了 **79%** 的方差 ([Bohn et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8373611))。Degen & Tonhauser (2021) 显示，逐人测量的连续先验比组均值先验好得多（BIC 2291 对 2586）([Degen & Tonhauser 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8563063/))。Barnett, Griffiths & Hawkins (2022) 用 0–100 滑块和 WAIC/LOO 支持了这样一个结论：只有当听者预期说话人有说服目标并且会出示最强证据时，弱证据才会 backfire ([Barnett et al. 2022](https://ar5iv.labs.arxiv.org/html/2112.03799))。这些成功共享同一个配方：先验和各个成分独立测量，条目数量足够（20–30 个以上），比较对象是删减模型。现有设计恰好三样都缺。

## 语义学文献否定了单一强度尺度，这才是重建的真正收益

当前模型把三个标记放在同一条效用轴的有序区间里，语义学文献不支持这种设定。对 ja，学界在一个非正式的核心上基本一致：ja 不改变断言内容 p，只附加一个非 at-issue、以说话人为锚的条件，即 p 无争议、已经确立，或者听者已知、可以当场验证 ([Zimmermann 2011](https://www.ling.uni-potsdam.de/~zimmermann/papers/MZ2011-Particles-HSK.pdf))。分歧在于这个条件的强度和类型。Kratzer 的"听者可能已经知道"很弱。Gutzmann 的 use-conditional 版本要求说话人相信 p 是共同知识，或者可以当场验证。Döring (2016) 的 Table 模型要求 p ∈ CG 但不在显著集合中，并指出：如果 p 实际上并未共享，听者要么 accommodate，要么必须拒绝；而拒绝只能是元层面的（"Woher soll ich das wissen?"），普通的"Nein"只能否定真值条件内容 ([Döring 2016](https://edoc.hu-berlin.de/18452/20218))。Viesel (2015) 更进一步，认为 ja 是关系性的：p 不用于回答 QUD，而是为说话人的下一个话语行为（例如请求或推荐）提供理由 ([Viesel 2015](https://platform.openjournals.nl/PAC/article/view/22343))。这个关系性成分有行为证据支持。Döring 与 Repp 的强迫选择实验中，ja 在 Background 关系中被选的比例为 .652，在 Justify 关系中为 .296 ([Döring & Repp 2019](https://doi.org/10.1515/9783110623093-002))。Seemann & Scheffler (2025) 发现，给一对模糊的分句加上 ja，读者选择因果连接词 deshalb 的比例会从 **6.99% 升到 17.34%** ([Seemann & Scheffler 2025](https://aclanthology.org/2025.dnd-16.1.pdf))。Döring 还记录了一种"操纵性"用法：说话人明知 p 并未共享，仍然用 ja 把证据标成不容质疑，以此间接支持自己的主张。这种用法只出现在 ja、doch、eben、halt 这类标示共享知识的小品词上 ([Döring 2016](https://edoc.hu-berlin.de/18452/20218))。

bekanntlich 和 soviel ich weiß 方面的文献几乎是空白，这既是风险，也是机会。IDS 语法把 bekanntlich 归入"evidenzbetonend-assertive"句副词，即通过联系共同知识来强调事态的证据性 ([grammis](https://grammis.ids-mannheim.de/systematische-grammatik/1313))。检索没有找到任何专门针对它的形式分析、实验或语料研究。Kroll & Roberts (2019) 对英语 of course 的分析提供了一个方法上的先例：uncontroversiality marker 以谁为锚是一个词汇参数；of course 在语义上只相对于说话人，面向听者的效果来自一般的语用推理 ([Kroll & Roberts 2019](https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/view/597))。按照这个思路，ja 的锚点是说话人与听者组成的二元组，或者"任何去查看的人"；bekanntlich 的锚点是泛指的社群。bekanntlich 又是可以前置的词汇副词，可能比 ja 更容易被直接否认，但这一点还没有人检验过。soviel ich weiß 同样没有形式分析，最接近的类比是削弱承诺的 wohl：只有 wohl 的版本允许接"Oder er ist zuhause"这样的 ¬p 续句 ([Zimmermann 2011](https://www.ling.uni-potsdam.de/~zimmermann/papers/MZ2011-Particles-HSK.pdf))。在证据方面，Vullioud et al. (2017) 显示，自信的建议更常被采纳，但一旦出错，信任损失也更大；换句话说，承诺越强，声誉暴露越大 ([Vullioud et al. 2017](https://libra.unine.ch/handle/123456789/25426))。

| 维度 | soviel ich weiß | ja | bekanntlich |
|---|---|---|---|
| 承诺强度 | 削弱 | 不变 | 不变 |
| 知识锚点 | 仅说话人 | 说话人–听者二元组，或当场可验证 | 泛指社群 |
| 意义类型 | 说话人取向的限定 | 非 at-issue 的 use-condition 或预设 | 词汇副词，可能可协商（未检验） |
| 关系性成分（p 为下一行为提供理由） | 无 | 有（Viesel） | 文献中未提出 |

这张表本身就是重建的主要理由。**在单一有序尺度下，结构上必然预测 bekanntlich 在推断目标和采纳上都不低于 ja；但数据中两者的推断目标几乎相同**，topic 内差值约为 1.6 分。多维语义则允许 ja 和 bekanntlich 都推高被推断的目标权重，同时以不同的方式影响采纳。现有文献能支撑四种相互竞争的机制，每种都有可检验的预测。

第一种是关系性链接。ja 把 p 标记为推荐的理由，听者于是把对 p 的信念传递到行动 A 上；bekanntlich 只断言 p 的认知地位。预测是：当 p 与 A 无关，或者 ja 句处在核心或 QUD 答案的位置时，ja 的优势会消失。

第二种是 accommodation 与协商的区别。Thoma, Becker & Kißler (2023) 发现，当内容是话语中的新信息、需要 accommodation 时，德语预设比断言更有说服力 ([Thoma et al. 2023](https://madoc.bib.uni-mannheim.de/64687/))。Lombardi Vallauri (2021) 认为，accommodation 占用了原本用于批判性评估的资源 ([Lombardi Vallauri 2021](https://doi.org/10.3389/fcomm.2021.610807))。由此预测：听者原本不知道 p 时，ja 的优势最大。

第三种是由知识锚点引起的可信度折扣。对于不知道 p 的听者来说，"众所周知 p"对他们本人显然不成立，于是他们会推断说话人在夸大，说话人的可靠性随之下降。预测是：bekanntlich 之后的信任评分低于 ja，并且信任中介了采纳上的差异。

第四种是对说服意图的推断。Barnett et al. (2022) 的弱证据逻辑、Pulapura et al. (2026) 的"protest too much"逻辑，以及 Fishman & Degen (2023) 所用的 Grice 式"doubt-or-denial"条件 ([Fishman & Degen 2023](https://escholarship.org/uc/item/2ck558fz)) 都意味着：最强的共识声明恰恰最适合在 p 有争议时使用，所以它反过来会泄露 p 是有争议的。

现有数据既没有测量听者是否已知 p，也没有测量 p 与 A 的关系或对说话人的信任。**因此这四种机制在现有数据上无法区分。**

## 最有希望的架构：Qing 式 CG 推断加 Yoon/Barnett 式目标推断

目前还没有任何 RSA 或 Bayesian 语用模型处理过 ja、doch、bekanntlich 或"of course"一类标记，所以只能拼装。最有前途的是一个混合模型，由三部分组成。第一，沿用 Qing et al. 对 (w, C) 的联合推断，但把 C 换成由少数几个命题构成的"说话人假定的 CG 状态"，以免对 2^|W| 个子集求和。第二，在说话人效用中加入 Yoon 或 Barnett 式的目标权重。第三，在采纳端沿用 Anderson 的区分，把"被接受进 CG"和"私人信念或行动采纳"分开。ja 的 use-conditional 内容可以借用 Qing & Cohn-Gordon (2019) 在 RSA 中实现 use-conditional meaning 的框架 ([Qing & Cohn-Gordon 2019](https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/view/610))。

备选集必须包含 bare 断言。Kaufmann & Kaufmann (2012) 指出，用不带小品词的断言表达共享信息，会违反"断言应提供听者新信息"的要求 ([Kaufmann & Kaufmann 2012](https://journals.linguisticsociety.org/proceedings/index.php/SALT/article/view/2635))。因此在竞争中，bare p 会让听者反推出"说话人不认为 p 已被共享"。没有 bare，各标记的意义只能相互界定，α、成本和 CG 先验之间可以自由此消彼长。字面意义写成 ⟨at-issue | 次级内容⟩ 的二维对，次级内容有两种实现方式：一种是对说话人状态的 felicity filter，不能被直接否认；另一种是听者据以更新、也可以否认的第二个命题。

| 备选 u | at-issue | 次级内容（来源） | 实现方式 | 主要涉及的潜变量 |
|---|---|---|---|---|
| bare p | p | 无；预备条件为 p 对听者是新信息（Kaufmann & Kaufmann） | 与带标记形式竞争，反推"说话人不视 p 为共享" | C_S, k_H |
| soviel ich weiß p | p | 说话人证据有限、承诺可撤销（类比 wohl；Goodman & Stuhlmüller 的 access） | 降低承诺强度与声誉暴露 δ | e_S |
| ja p | p | B_S(CK_{S,H} p ∨ 当场可验证 p)（Gutzmann）；可选 Explains(p, 推荐 A)（Viesel） | 对说话人状态的 felicity filter | C_S, R(p, A) |
| bekanntlich p | p | Known_G(p)，G 为泛指社群（grammis） | 可协商的第二命题，听者用自身的 k_H 检验 | C_S（社群层）, r |
| wie wir wissen p（可选） | p | K_we(p)，Potts 式 as-parenthetical CI ([Potts 2005](https://web.stanford.edu/~cgpotts/dissertation/potts-dissertation-abstract.html)) | 显式，但锚定在对话双方 | 用于拆分"显式 vs 小品词" |

潜变量包括以下几项。θ 是推荐行动 A 的价值（或者 p 为真），其先验来自逐人测量。说话人状态 σ = (C_S, e_S, r)：C_S ∈ {二元组共享, 社群已知, 私有}，e_S 是证据强度，r 是可靠性类型。k_H 表示听者是否已知 p。β 是说话人的说服权重。Grove & White 比较了事实性投射的模型，发现离散混合模型在四个数据集上都比渐变模型拟合得好（此处依据检索摘要，未读全文）([Grove & White](https://lingbuzz.net/lingbuzz/007450))；Fang et al. 也采用离散的说话人类型。因此 β 和 r 宜取少数几个离散类型，而不是沿用当前的连续三维网格。说话人和听者可以写成：

$$
S_1(u \mid \theta,\sigma,\beta) \propto \mathbb{1}[\mathrm{fel}(u,\sigma)]\cdot\exp\Big(\alpha\big[(1-\beta)\log P_{L_0}(\theta \mid u, C_S) + \beta\,\mathrm{argstr}(u) - \mathrm{cost}(u) - \delta(u)\,P(\text{secondary content false}\mid\sigma)\big]\Big)
$$

$$
L_1(\theta,\sigma,\beta \mid u,\kappa) \propto S_1(u \mid \theta,\sigma,\beta)\,P(\theta \mid \pi_{it})\,P(\sigma \mid \kappa)\,P(\beta)
$$

其中 κ 是语用争议语境，π_it 是被试 i 对 topic t 的测量先验，P(β) 采用 truth-default 先验。效用的形式直接来自本项目第一作者参与的论证 RSA：U = β·log P_L0(s|⟦u⟧) + (1−β)·argstr(u, H0, H1) − cost(u)。这里把 β 的方向翻了过来，让它表示说服权重。Carcassi, Wang, Cummins & Franke (2026) 的比较显示，maximin 和 model-free 两种 argstr 都优于 Merin 的对数似然比 ([Carcassi et al. 2026](https://escholarship.org/uc/item/2bq1d71z))；也可以改用 Fang et al. 的 V_pers = E_L0[θ | u]。δ(u) 是声誉暴露：对显式、可检验的 Known_G 最大，对 ja 居中，对 soviel ich weiß 最小。如果要刻画"说话人避免显得有偏"，可以再加一层 S2，引入 Barnett et al. 附录 E 的偏向成本 C(u) = E_{β∼L1(·|u)}[|β|]，或者 Yoon et al. (2020) 的自我呈现效用 ω_pres·log P_L1(φ | u) ([problang ch. 9](https://www.problang.org/chapters/09-politeness.html))。"bekanntlich 暴露了高 β，因而被打折"这一想法，在形式上就落在这里。

链接函数决定了比较是否公平。目标滑块对应 E_L1[β | u, κ]，与 Yoon et al. (2016) 目标推断实验的链接方式一致。采纳滑块不应被当作对 p 的后验，而应写成从测量先验出发的一次更新：μ_adopt = π_it + ρ_i·(E_L1[θ | u, κ] − π_it)。其中 ρ_i 是 Anderson 式的个体接受率，ρ_i = 0 对应"接受进 CG，但私下并不相信"。这种写法也与 Sumers et al. (2024) 把行动相关效用和认识效用分开的做法相容 ([Sumers et al. 2024](https://doi.org/10.1037/rev0000437))。两个滑块都应使用 ordered beta 或 censored-normal 似然 ([Kubinec 2023](https://www.cambridge.org/core/journals/political-analysis/article/ordered-beta-regression-a-parsimonious-wellfitting-model-for-continuous-data-with-lower-and-upper-bounds/89F4141DA16D4FC217809B5EB45EEE83); [Cremers et al. 2023](https://arxiv.org/abs/2202.07023))，**而且 RSA 与所有基线必须共用同一个链接层**；否则噪声参数会吸收失配，使两者看起来差不多。最后，按照 Franke & Degen (2016) 的思路，可以把总体写成语用听者与 offset 或字面听者的混合：P(y) = λ·P_RSA(y) + (1 − λ)·P_offset(y)。这样当前的基线就嵌套在模型内部，λ 的后验直接回答"有多大比例的被试在做这种推理"。实现上，memo 能把枚举式递归推理编译成可微的 JAX 数组程序 ([memo](https://github.com/kach/memo))，外层再套 NumPyro NUTS，并计算 PSIS-LOO/LOGO。WebPPL 适合做原型，但用于 8 折 × 多个变体的 MCMC 评估太慢 ([problang BDA](https://www.problang.org/chapters/app-04-BDA.html))。

在现有数据上，这个架构能做的事有限，但不是零。它能把理论讲清楚，取代那条已被语义学文献否定的单一尺度。它能做样本内的 BDA，并检验多维说话人在产出 LOTO 中能否扩大目前 0.0037 nats 的微弱优势。它还能跑一个便宜而且诚实的检验：**一个理解端链接参数不超过两个的重建模型，能否把 LOTO RMSE 从 calibrated RSA 的 7.34 降到 marker-only 的 4.49 附近**。在现有数据上，现实的成功标准是"用更少的参数、带着机制和 offset 打平"，而不是击败它。它做不到的事情包括：区分上一节的四种机制，预测采纳，以及在新 topic 上稳定地胜过 offset。原因是它所需要的变量没有被测量，而第一节所说的压缩两难依然存在。

## 新实验补齐五个条件，RSA 才有机会赢

第一，要有锚点和完全交叉。每个 topic × 争议水平都应包含 bare、soviel ich weiß、ja、bekanntlich 四种形式，用 Latin square 在被试间平衡，不再由产出模型分配 marker。产出任务的选项也应加入 bare，必要时再加"不说"，这样说话人模型才能学到人们什么时候不用标记。资源允许的话，再加入 wie wir wissen 和 doch，以拆开目前被 ja 与 bekanntlich 混在一起的两个维度："显式 vs 小品词"和"二元组 vs 社群"。

第二，要逐人测量先验。在呈现关键句之前，分别测量 p 的可信度、p 是否被普遍知道或接受（共识先验）、对推荐行动的事前采纳，以及被试是否已经知道 p。Degen & Tonhauser (2021) 中个体先验的明显优势说明，只做 topic 层面的 norming 不够 ([Degen & Tonhauser 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8563063/))。Cremers et al. 把先验滑块冻结并保持显示，这种做法精度高，但有要求效应的风险；单独设一个先验区块，或者设一个被试间的先验组，是折中方案 ([Cremers et al. 2023](https://arxiv.org/abs/2202.07023))。有了事前采纳，"没有模型胜过常数"这个结果才有机会改写成"从先验出发的更新"。

第三，要制造 offset 无法迁移的交互。饱和 offset 模型需要为每个 marker × 条件格配一个自由参数，而且这些参数带不到新 topic；RSA 则用少数共享参数预测整个交互模式，这正是两者的区别所在。下表列出最有区分力的操纵。表中的预测由上一节的机制推出，属于推断，而不是文献结论。同时应把对说话人的信任和感知到的共识作为中介变量来测量。

| 新操纵或测量 | CG-RSA 的预测 | 对应机制 |
|---|---|---|
| 听者是否已知 p（k_H） | p 为新信息时，ja 的采纳优势更大 | accommodation（Thoma et al. 2023） |
| p 是否构成推荐行动的理由 R(p, A) | p 与 A 无关时 ja 的优势消失，bekanntlich 不受影响 | 关系性链接（Viesel；Seemann & Scheffler） |
| 说话人可靠性或倡导者身份 | 倡导者用 soviel ich weiß 或 bare 时，采纳低于基线；bekanntlich 推高推断目标，但采纳增益缩小 | 弱证据与说服意图（Barnett et al.；Fang et al.） |
| CG 状态是否已在语境中确立 | 已确立时，ja 与 bare 在推断目标上的差距缩小；未确立且有争议时，ja 与 bekanntlich 都推高 β | Qing/Warstadt 式 CG 推断 |
| 对说话人的信任评分 | bekanntlich 之后低于 ja，并中介采纳差异 | 锚点导致的可信度折扣（Kroll & Roberts；Vullioud et al.） |

第四，要增加条目数量。8 个 topic 只能给出 8 个噪声很大的折，topic 层面也几乎没有可以解释的协变量变化。有说服力的先验驱动 RSA 检验通常使用 20–30 个以上的条目 ([Tessler & Goodman 2019](https://ar5iv.labs.arxiv.org/html/1608.02926); [Degen & Tonhauser 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8563063/))。建议扩展到 **24–40 个 topic**，同时减少每人每个 topic 的试次，并让 topic 的选择覆盖测量先验的整个范围，这样 LOGO 才有统计功效 ([Bürkner, LOGO-CV](https://paulbuerkner.com/talks/pdf/LOGO_CV_poster.pdf))。

第五，要事先定好评估协议。产出和理解最好来自同一批被试；做不到的话，至少要显式建模听者类型的异质性，以免重演 Cremers 式的跨任务不一致。在拟合之前固定共用的链接层，给基线提供同样的测量协变量，把 topic 层面的 LOGO elpd 设为主要指标，bridge sampling 得到的 Bayes factor 作为次要指标。然后至少预注册一个零参数的留出预测。例如，只用 bare 和 ja 条件拟合，固定语义后预测 bekanntlich 和 soviel ich weiß；或者用可靠说话人的条件拟合，预测不可靠说话人的条件。这正是 Bohn et al. 得到 79% 结果的模板。收集数据之前，还应先在拟定的设计上做参数恢复模拟。目前没有任何文献给出这类模型所需 topic 数或试次数的功效分析，所以这一步不能省。

在做这一切之前，还有一件几乎不花成本的事：用现有数据对 ja 与 bekanntlich 的采纳差异做一次留一 topic 的稳健性分析，即采用当前确认性模型的似然、加入被试效应，重做上文的 topic 固定效应检查。如果这个差异经不住去掉 klimawandel，新实验就应该以推断目标为主战场，因为那里的效应稳健，而且有 Yoon et al. 的直接先例；采纳则作为检验 accommodation 和信任机制的次要因变量，而不是整套理论的出发点。

## 结论

这次评估最主要的认识变化是：**per-marker offset 不是 RSA 的竞争对手，而是 RSA 要解释的对象**。在现有设计中，offset 是对数据最诚实的概括，因为听者面对的变化几乎都由 marker 身份承载，没有留下可以由机制解释的剩余变化。只有当设计让 offset 随测量变量系统地变化时，RSA 才可能用少数共享参数取代一张随条件变化的 offset 表，并迁移到新的 topic。这里的测量变量包括听者是否已知 p、共识先验、说话人可靠性和理由关系。所以"推倒重来"的正确顺序是先换实验，而不是先换模型，并且把模型和设计一起预注册。当前论文可以如实报告三点：推断目标效应稳健；在 LOTO 中 RSA 项没有带来增益；采纳上的 dissociation 受设计所限。这比硬塞进一个更复杂的模型更有说服力。

还有一个可能被低估的发现：现有 noisy-threshold 模型失败的直接原因并不是缺少备选，而是听者把标记读得比说话人实际使用它们时更具策略性。产出端目标强度对 marker 选择的效应在 probit 尺度上只有 0.24（95% CrI [0.07, 0.42]），据此反演出的目标后验在各 marker 之间只差约 6 分；而在理解端，相对 soviel ich weiß，ja 和 bekanntlich 让推断目标高出约 11–12 分 ([production_exp_result.md](../analysis/production_exp/production_exp_result.md); [analysis_data.csv](../analysis/comprehension_exp/data/analysis_data.csv))。这本身可以作为一个关于"听者高估共识标记的策略性"的实质假设来检验：同一批被试先产出、后理解，就能直接测出这个差距。如果差距成立，它比任何 RSA 拟合优度都更直接地回答了共识标记在说服中的作用。

## 更正：ja 与 bekanntlich 采纳差异的留一 topic 检验（2026-10-16）

正文第一节说"在 topic 固定效应下，ja 相对 bekanntlich 的采纳优势只有约 3 分，且不显著；去掉 klimawandel 后降到 1.6"，并据此认为这个 dissociation"还算不上可靠的待解释现象"。这个判断来自对 0–100 原始分数做的 OLS，没有被试效应。由于每个被试都看过多个 topic，被试效应对识别这个对比很关键，那次检查因此低估了差异。

之后按确认性 categorical beta 模型（[08_categorical_beta_models.R](../analysis/comprehension_exp/08_categorical_beta_models.R)：相同先验和似然，被试与 topic 随机截距）做了留一 topic 检验，并另跑了两个敏感性版本：一个加 item 随机截距 `(1 | topic:pc_prag)`，一个把 topic 换成固定效应 ([12_marker_contrast_loto.R](../analysis/comprehension_exp/12_marker_contrast_loto.R); [12b_adoption_topic_fe_check.R](../analysis/comprehension_exp/12b_adoption_topic_fe_check.R))。采纳上 bekanntlich − ja（0–100）的结果如下：

| 去掉的 topic | 低 pc_prag | 高 pc_prag | 两水平平均 |
|---|---|---|---|
| 无（全数据） | −8.8 [−16.2, −1.1] | −2.9 [−10.9, 5.1] | −5.8 [−10.9, −0.9] |
| klimawandel | +1.6 [−7.6, 11.2] | −10.3 [−18.9, −1.5] | −4.3 [−10.2, 1.7] |
| 其余 7 折范围 | −14.7 到 −8.4 | −3.4 到 +2.2 | −6.2 到 −5.1 |

item 随机截距版本和 topic 固定效应版本的结果几乎相同。topic 固定效应版本全数据平均为 −5.7 [−10.5, −0.9]；去掉 klimawandel 后，低争议 +2.9，高争议 −11.3，平均 −4.2 [−10.1, 1.8] ([marker_contrast_loto.csv](../analysis/comprehension_exp/data/marker_contrast_loto.csv); [adoption_topic_fe_check.csv](../analysis/comprehension_exp/data/adoption_topic_fe_check.csv))。推断目标上，bekanntlich − ja 在每一折都接近 0。

修正后的结论分三点：

- **dissociation 本身站得住。** ja 与 bekanntlich 推断出的说话人目标同样强，但 bekanntlich 的采纳约低 5 分。8 折中都是 bekanntlich 更低，P(<0) ≥ 0.92。
- **dissociation 与语用争议的交互站不住。** 低争议下的 −8.8 和"ja credibility discount"都依赖 klimawandel 一个 topic。去掉它之后，差异转移到高争议。
- **对重建的含义。** 采纳端仍然有一个值得解释的现象，但它是 marker 的主效应，不是 marker × 语境的交互。第三节的四种机制里，不依赖语用争议的几种（关系性链接、accommodation、锚点导致的可信度折扣）仍然是候选。新实验应把采纳差异作为一个预注册的主效应来复制，同时以推断目标为主要因变量。另外，新实验的备选集中应包含 null utterance。
