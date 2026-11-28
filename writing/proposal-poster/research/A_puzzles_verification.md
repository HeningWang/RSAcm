# 路线 A 报告的对抗式核查

核查对象：`research/A_puzzles.md`。2026-11-27。报告本身没有改动。

核查方法：
- 原文：用报告运行时下载的 PDF 转文本（scratchpad `dl/`：Viesel 2015、Zimmermann 2011、Döring 2016、K&K 2012、Egg & Zimmermann 2012、Seemann & Scheffler 2025）逐例对照。
- 书目：Crossref 核对 DOI。Rojas-Esponda 2014 看了 SuB 页面的摘要。
- 模型：在 conda 环境 RSArg 下重跑 `commitment_v4.py` 的探针，代码没有改动。脚本在 scratchpad 的 `probe*.py`。

判定：**成立** / **削弱**（方向对，但有错误或说过头）/ **驳倒**。

---

## 逐条判定

1. **削弱**。原文部分成立：Viesel (3) 原文写的是 "merely provides the background"，"not mistake p for a complete answer"，靠的是话语角色；Zimmermann (8a) 标 #。§4.1 的数字逐格重现（d = .05：ja .215，bare .273，回应 .67 / .20 / .13）。说过头的有三处：
   - R2 测的是 H 的**接受率**，不是 ja 的适切或产出；
   - R2 在 no_standing 和 box 下都是 90%，比完整模型的 75% 还高。所以 R2 根本不靠 standing，"靠低 d 推出"也只说对一半，bare 同样过线；
   - 探针是陌生人语境（local_mean .6），没有对"H 不知道 p"做条件化，只有回应那一列取了 x_H = .45。

2. **成立（小修）**。seed = 1 时重现 20/100，20 组全是 cost_ja < cost_bare。seed 0 / 2 / 42 的结果是 19、18、15，同样全部满足 cost_ja < cost_bare。令 cost_ja = cost_bare 后，100 组里 ja 一次也没胜出。要改的地方：
   - "永远没有正面价值"不严格。关掉 accountability 且成本相等时，ja .2236 > bare .2234。这是 challenge_standing 吸走了一部分 challenge_content 的概率质量，正值极小；
   - §4.2 的"默认 .159 vs .278"实际出自 local_mean = .6（文中写 .85）。在 .85 下是 .175 vs .258，结论不变。

3. **削弱**。三例**不是**"只差 p 是否回答 QUD"：
   - (8a) 对路人没有任何问题在先。Zimmermann 自己把它归为 "breaking news"（H 不共享），差别其实在有没有被支撑的 q（报告 P1 正文也这么说）；
   - 三例的熟悉度不同（Anna 和 Bela 是熟人，另两例是路人或提问者），而 v4 里熟悉度本来就是变量；
   - "S 是权威"在 (8b) 和 Cedrick 例里都没有依据；
   - 报告第 115 行"p 都是说话人自己的事"对 Cedrick 例是错的，p 是关于第三人的事。

4. **削弱**。Rojas-Esponda 2014 核实无误：unfocused doch 按原来的方式重新回答一个已关闭的 QUD。但"只加一个成分"说过头了：
   - P2 和 P3 还要 K（把 doch 作为新词项放进备选集，带词条），报告 §8.1 自己也把 K 单列；
   - P5 另要改效用（QUD 相对的信息效用，或把 E3 放进效用），还要一个反预设推理，这个推理 v4 里不存在；
   - R 并入 Q 是 [我们的推导]；
   - 这些都还没有实现或模拟过，只是猜想。

5. **削弱**。Döring (43) "#ja / doch" 属实，但 Döring 的解释是 A 的问题表明 A 不知道，加上 ja 的 factive 成分，**不是**和 doch 竞争。把它读成竞争是我们的推导，报告没有标出来。反例在同一页：(42) 是 "#ja / doch" 都坏，(44) 问句也是两者都坏，所以"# 多半来自竞争"不成立。另外两处要改：
   - K&K 2012 §5 转述 Grosz 用 Maximize Presupposition 解释"特定语境中 ja 不行、doch 可以"，属实。但出处是 Grosz (t.a. = CLS 46, 2010) "German *doch*: an element that triggers a contrast presupposition"，**不是** Grosz 2020（见更正 1）；
   - softmax 的 S1 只有在 α 高或效用差大时才会"接近零"，这不是自动结果。

   Schlenker 2012（NLS 20(4): 391–429）核实无误，宜写成"部分归约为 Gricean 推理"。

6. **削弱**。CSV 数字属实：R1、R4、A3 在完整模型里 1.00，no_standing 和 box 下 0.00。Döring (41) 原文属实。但这组 100/0 是**构造上**的，不是推出来的：
   - no_standing 时 challenge_standing 的效用被设成 −∞，R1 和 R4 的 margin 自然 ≤ 0；
   - A3 只是对 `common_ground` 做集合检查（返回 ±1），是重述定义。

   所以"最干净的证据"应改成"standing 的定义性后果"。"没有实验"是检索为负，不能断言。

7. **削弱**。这是推导，报告也标了，但有两处错：
   - 表里 T1 一列写"nicht klar 只看 d"，可是 T1（CG 预设）里没有 d，前后不一致；
   - "第一次分开"不对。proposal 自己的表（A1 行 T1 ✗、T2 ✓）和 X2 已经区分了 T1 与 T2。

   "低 d、H 不知道的格子是 R1 与 R2 的分界"这一点成立。

8. **削弱**。各家条件转述大体属实，核对了 Zimmermann (5)/(6)、K&K (9a) "from information already available or in the immediate surroundings"。但这不是一个单维的强度梯度：
   - Kratzer 的"就 S 所知 H 可能知道"和 K&K 的"能查到"互不蕴涵。p 可以查得到而 S 确知 H 不知道，也可以 H 可能知道却查不到；
   - Zimmermann 的第二个析取支是"H 已有足够证据"，不是"能查到"；
   - Viesel 并非"无要求"，她明确采纳了 K&M 的 "not an issue"（Viesel 2015: 420）；
   - proposal 漏掉 "might know" 一档，部分原因是 T1 错把 Kratzer 1999 标成 CG 预设。

9. **成立（附注）**。三处原文例句属实。Döring 脚注 1 原文是 "visual evidence in the current utterance situation"。proposal 第 52 行确实写着"并入 A1 的无争议"。附注两点：
   - K&K 把"周围可见"和"现有信息"放在同一个 findability 条件里，所以第二维是"可获得性"，不只是知觉；
   - 与 P1b 的冲突不是合并 P7 才有的：v4 在低 d 下已经放行 P1b（见第 1 条）。另外 Zimmermann 把 (39) 的惊讶归给感叹语调（K7）。

10. **成立**。逐项核实：
    - Zimmermann (29) 转述 Kaufmann 2004；Viesel (11)；Trotzke（Studia Linguistica 72(2)，2016 在线，2018 成刊）；
    - Viesel & Freitag 2019 摘要原文为 "ja is strongly dispreferred in RQs"；
    - Viesel 脚注 5 对 Döring "accommodate or reject"；
    - Döring Table 9.1 为 .652 / .296（N = 48）；
    - S&S Exp 2 原文为 6.99% → 17.34%（N = 100）。

    小注：.652 / .296 出自 Döring 2016 博士论文，标成"Döring & Repp"时应注明是论文版数据。

11. **削弱**。G3、correction_owed、blame、E1 没有 *ja* 文献支撑，这一点成立；CSV 显示 A2 在 no_standing 下是 1.00，E1a 在 box 下是 1.00，也属实。问题在另外两点：
    - "accountability 只为 E3 和 community/personal CG 所需"漏了 P3。纠正语境检验（熟人 S，x_S = .85，o 从 .95 换成 .05）重跑结果：完整模型 94/100，去掉 standing 14/100，去掉 accountability **0/100**。而这正是 Zimmermann (8c) 那类 *ja* 的 puzzle，报告 P3 自己也写了"S 与 A 给出分级下降"，§8.2 却没有算进去；
    - "双重计价"对 standing 挑战不成立。v4 里 challenge_standing 的效应等于 accept（`response_effects` 中 `out[0] = out[2]`），回应预判对 standing 挑战不计任何价，只有 liability 计价。重叠只出现在内容挑战上：overclaim × content_warrant，加上 challenge_content 造成的说服损失。

---

## 更正清单

1. **出处错置**：Maximize Presupposition 解释 ja/doch 互补，K&K 2012 引的是 Grosz (t.a.)，即 CLS 46（2010）的 *German doch: an element that triggers a contrast presupposition*。K&K 2012 不可能引 Grosz 2020。§2 表中 Grosz 2020 一行、§0.3、§3 P3 都要改；参考文献要补 Grosz CLS 46。Mate-Tee (17b–c) 按 `ja_puzzles.html` 出自 Grosz 的 Semantics Companion 草稿（2016），仍未核实。
2. **S&S 2025 Exp 1 转述过头**：原文写 preferred vs. dispreferred 的主效应不显著（p = .815）；显著的是交互，即加小词时 dispreferred 关系掉得更多，而且只在卫星位置成立。"ja 几乎只出现在卫星里"是论文 §2–3 的语料观察，不是 Exp 1 的结果。另外原文写道，四种关系里都是不带小词的句子评分最高，这与 P5 有关，报告没有提。
3. **§3 P1 第 115 行**："p 都是说话人自己的事"对 Cedrick 例是错的；"a 和 b 在 W 上一样"也要改写成"H 都不知道 p，d 都低"。
4. **§4.2 语境参数**：.159 / .278 来自 local_mean = .6（熟悉度 20，o = .95）；文中写的 .85 对应 .175 / .258。20/100 那个数是在 .85、seed = 1 下得到的；在 .6 下是 7 到 11 组，同样全是 cost_ja < cost_bare。
5. **R2 的诊断力**：要说明 R2 在 no_standing 和 box 下都是 .90，不依赖 standing。所以"v4 用低 d 推出 Cedrick"应改为"v4 的 R2 只测接受率，bare 同样满足"。
6. **R1 / R4 / A3 的 100/0** 是 lesion 去掉回应选项后的构造性结果；A3 是定义检查。§0.4 和 §3 P4 的"最干净证据"要降级。
7. **§3 P4 表**：T1 一列不该出现 d；"T1 与 T2 第一次可区分"与 proposal 的 A1 / X2 矛盾。
8. **§2 梯度**：改成"两个维度"（H 的认识状态 vs. 证据的可获得性），不要写成单一强度序；Viesel 要归到 K&M 档；顺带指出 proposal T1 把 Kratzer 1999 标错了。
9. **§0.3、§3 P3**：把 Döring (43) 读成竞争要标 [我们的推导]，并列出反例 (42)、(44)（ja 和 doch 都 #）。
10. **§8.2 accountability**：补上纠正语境检验（去掉 accountability → 0/100）；"双重计价"只限于内容挑战。
11. **§0.2 / §8.1**："唯一需要新增的成分"改为"Q + K，P5 还需要改效用"，并标明尚未实现。
12. **P3 纠正检验的比例**：重跑得 94%（seed = 1），`ja_puzzles.html` 写 95%，不在 suite 里，种子不明。去掉 standing 得 14%（html 写 17%）。

已核实无误（不用改）：Viesel (2)、(3)、脚注 3、脚注 5、(6)、(8)；Zimmermann (5)、(6)、(8a–c)、(28)、(29)、(30)、(35)、(39)、(44)–(47)；Döring (41)–(44)、(47)、(54)、(55)、§4.1.2 的 Krifka 引文、脚注 1、§10.2.4、Table 9.1；K&K (3)–(7)、(9)–(11)、§2.2.1、"derogatory or reassuring"；Egg & Zimmermann (1)、(2)、(7)、(10)、(11)；Rojas-Esponda 2014；Schlenker 2012；Viesel & Freitag 2019；以及抽查的 DOI（Viesel 2015、K&K 2012、Grosz 2020、Trotzke、S&S 2025、Döring & Repp 2019、Yates et al. 2026）。
