# 路线 A：从 *ja* 的 puzzle 推出模型所需的最少成分

状态：独立调研报告，2026-11-27。只读了 `proposal_draft.md`、`ja_puzzles.html`、`outline_v4.md`、`commitment_v4.py`、`phenomena_v4.py`、`results/ablation_v4.csv`，以及项目自己的 `research_notes/`；没有读 `research/` 里其他层的报告。

核实标记：**[原文]** = 本次读过原文（PDF 转文本）；**[转引 X]** = 只在 X 里读到；**[未核实]** = 找不到原文或出处。**[我们的推导]** = 把某个分析套到某个例子上得到的结论，原作者没有这样说。**[待定]** = 要一起拍板；**[弱点]** = 最容易被问倒。

---

## 0 结论先行

1. **v4 推出的是 puzzle 的方向，但有两处机制与文献对不上。**
   - R2（"Viesel 2015 的 explanatory *ja*"）在 v4 里靠的是低可争议度 *d*。Viesel 的 Cedrick 例靠的却是话语角色：*p* 不回答当前 QUD，而是为另一个话语行为作背景。用同一个低 *d* 机制，v4 也会放行 Zimmermann (2011) 标为 # 的 *Ich habe ja eine Tochter*（对路人）。探针里，*d* = .05、H 不知道 *p* 时，*ja* 的产出概率 .215，bare .273，两者几乎一样（§4.1）。
   - 在 v4 里，*ja* 永远没有正面的语用价值。100 组随机参数中，*ja* 的产出概率高过 bare 的 20 组，全部满足 cost_ja < cost_bare（§4.2）。也就是说，"为什么要用 *ja*"现在由 cost 参数规定，而不是推出来的。这正是冗余之谜（P5），也是 K&K 2012 "省掉 *ja* 会违反 hearer-new 要求" 那条观察。
2. **缺的成分只有一个，就是 QUD（哪些问题在桌面上、谁公开承诺了什么）。加上它，可以同时拿下五个 puzzle：**
   - hearer-new *ja* 时可时不可（P1）；
   - wh 问句的回答里不能用 *ja*（P2）；
   - 纠正语境里 *ja* 让位给 *doch*（P3，前提是 *doch* 进入备选集）；
   - 冗余之谜（P5）；
   - 话语关系偏好（P6）的一半。

   *doch* 在文献里已有现成的 QUD 分析（Rojas-Esponda 2014：*doch* 重新回答一个已关闭的 QUD）。所以 QUD 满足 proposal §1.3 的门槛："一个机制同时拿下两者"。
3. **文献里的 # 多半是备选竞争的结果。**
   - Grosz 用 Maximize Presupposition 推 *ja*/*doch* 的互补（转引 K&K 2012）。
   - Döring (2016) 的 (43) 里，*#ja* 与 *doch* 并列：同一个位置，*doch* 好，*ja* 坏。

   RSA 里，如果备选集含 *doch*，*ja* 的概率会被压到接近零，不需要另加规定。这回答了 proposal 的 [弱点]"文献是二值 #，我们是分级"：# 应该对应"有更好的备选时 S1 概率接近零"，这本身可以检验（去掉 *doch* 选项，*ja* 应该回升）。
4. **最有诊断力、又能马上做的 puzzle 是拒绝不对称（P4）。** 要把它拆成两种元层面挑战：
   - "Woher soll ich das wissen?" 针对"你已经知道"；
   - "Wieso, das ist doch nicht klar" 一类针对"你没有理由怀疑"。

   T1（CG 预设）、T2（无争议性，v4 现状）、K&M/Viesel（"不是待议问题"）对这两种回应的预测不同。文献里没有任何实验测过 *ja* 的拒绝方式。
5. **没有 puzzle 支撑、可以考虑拿掉或降级的成分**：
   - *bekanntlich* 的公众汇聚（G3 权重 1 − *d*）；
   - correction owed 和 blame 两个读数；
   - public_record（E1）。

   accountability 只由社会意义（E3）和 community/personal CG（P2/P3 现象）支撑，在 *ja* 文献内部没有独立 puzzle。另外它和"S 预判 H 的回应"在功能上部分重叠 [弱点]。

---

## 1 记号：v4 的成分与缺失成分

| 代号 | 成分 | v4 里在哪 | 状态 |
|---|---|---|---|
| **S** | standing 对象：*ja* = "H 会不经争议接受 *p*"，警告强度 *d*·(1 − *x*_H) | `standing_warrant` | 有 |
| **A** | accountability：liability = 预期要回答的、有理据的挑战的代价 | `liability`，`blame`，`correction_owed` | 有 |
| **I** | 说话人推理：H 反推 S 的 (*x*_S, *g*, *o*) | `listener_posterior` | 有 |
| **U** | CG 更新：接受的对象留下，挑战移除被挑战的对象 | `common_ground`，`response_effects` | 有 |
| **N** | null utterance 与 bare 作为备选 | `UTTERANCES` | 有 |
| **W** | H 对 *p* 的证据：可争议度 *d*、H 的信度 *x*_H、熟悉度 *n* | `Context`，`Params` | 有，但只有一个"怀疑理由"维度，没有"能否查到 / 能否看到" |
| **Q** | QUD / 激活：当前问题是什么；¬*p* 是否被公开承诺或激活；*p* 是否回答当前问题 | — | **缺** |
| **R** | 话语关系：*p* 支撑的另一个话语行为 *q* | 文档字符串明说"support relation … left out" | **缺** |
| **K** | 更丰富的备选：*doch*、*wohl*、"wie du weißt" | — | **缺** |
| **E** | 嵌入 / 视角转换 | — | 缺（不建议做） |
| **F** | 句类 / 言语行为（疑问、祈使） | — | 缺（不建议做） |

---

## 2 文献地图：各家对 *ja* 说了什么

| 分析 | *ja*(*p*) 的条件 | 意义类型 | 核实 |
|---|---|---|---|
| Thurmair 1989 | 特征 KNOWN_H；*doch* = KNOWN_H + CORRECTION | 描述性特征 | [转引 Döring 2016] |
| Lindner 1991 | *p* 真，且 S 认为 *p* 无争议，即此刻没有被激活的、与 *p* 矛盾的 *q* | 改造 ASSERT | [转引 Zimmermann 2011，(5)] |
| Jacobs 1991 | 把 ASSERT 改成 J-ASSERT，条件作为意义公设 | illocution 修饰 | [转引 Zimmermann 2011]；Grosz 归入"弱版本"一族 [未核实] |
| Kratzer 1999 | *p* 真，且就 S 所知，H **可能**已经知道 *p* | meaning+ 的适切条件 | [转引 Zimmermann 2011，(6)] |
| Karagjosova 2003/2004 | S 主动相信 *p* 是 S、H 的**活跃**共同知识；*doch*：显性但不活跃 | 言语行为修饰 | [转引 Döring 2016] |
| Kratzer & Matthewson 2009 | S 认为 *p* "firmly established"，因此不把"是否 *p*"当作当前或将来探究的问题 | expressive presupposition | [转引 Viesel 2015、Egg & Zimmermann 2012、Döring 2016]；原件是 SULA 5 的讲义，[未核实] |
| Zimmermann 2011 | 沿用 Lindner；无争议 = S 认为 *p* 已在 CG，**或** H 有足够证据判断 *p* 为真 | 倾向 Jacobs 的 illocution 修饰 | [原文] |
| Kaufmann & Kaufmann 2012 | 无争议性：在 c 这样的情境里，想弄清 *p* 的理性主体通常能从现有信息或周围环境弄清；*ja* 加"c 正常"，*doch* 加"c 不正常" | Stalnaker 式说话人预设 | [原文] |
| Repp 2013 | RETRIEVE = λ*p*.*p*；CG 蕴涵或隐含 *p*，且上一句没有蕴涵、预设或隐含 *p* | CG-management 算子 | [转引 Döring 2016] |
| Gutzmann 2009/2015 | use-conditional：S 相信 *p* 是 S、H 的共同知识，或可当场验证 | use-condition | [转引 Viesel 2015]；2015 年专著只核实到书目 |
| Viesel 2015 | ⟦*ja*⟧(*p*)(*q*)：*p* 真，*p* 不用来回答 QUD，且 *p* 解释 *q*（*q* = S 另做一次断言、提问或请求）。CG 条件既不充分也不必要 | 关系性；不是预设，也不需要 accommodation（脚注 5） | [原文] |
| Döring 2016 | (55)：定义当且仅当 φ ∈ CG(c) 且 φ ∉ SAL(c)。φ 仍上桌，标为 φ^CG，可被反对。另提 Krifka 式读法：*ja* 提议 H 也承诺 φ，"a commitment S2 has already anyway"（§4.1.2） | 定义条件 + 表模型；"factive component" | [原文] |
| Bross 2012 | CG 取向的概述 | — | [部分核实]：只在 Wikipedia 引文和一份非官方副本里见到，无 DOI |
| Grosz 2020 | 综述；*ja* 的预设严格弱于 *doch* → Maximize Presupposition | expressive presupposition | 书目 [原文]（DOI 见文末）；内容 [转引 K&K 2012 与项目 `ja_puzzles.html`] |

**观察**：条件可以排成一个强度梯度，而这个梯度正好是 v4 standing 条件可以选的读法：

- 最强：*p* ∈ CG（Döring、Repp）；
- 活跃共同知识（Karagjosova）；
- H 有证据或能查到（Zimmermann 的第二个析取支，K&K）；
- H 可能知道（Kratzer）；
- H 没有理由怀疑 / 不是待议问题（Lindner、K&M、Jacobs）；
- 最弱：Viesel 不要求任何人知道。

v4 选的是"H 没有理由怀疑"那一档。proposal 维度 1 的 T1–T6 是这个梯度的抽样，但漏了中间两档（"H 能查到"和"H 可能知道"）。这两档与 P1、P7 关系最密切。**[待定]** T 空间是否补上 T2′"可查到"（K&K）？

---

## 3 Puzzle 清单

每个 puzzle 分五项：最小对立及文献判断；哪些分析失败、为什么；最小成分；v4 现状；概率模型能加的新分级预测。例句的判断照原文标注；"OK"表示原文没有标星号或 #。

### P1 hearer-new *ja*：什么时候可以，什么时候不行

**最小对立**

| | 例句 | 判断 | 出处 |
|---|---|---|---|
| a | Anna："Cedrick 十年没消息了，你呢？" — Bela: *Also – Cedrick hat ja vor fünf Jahren Didi geheiratet, und jetzt haben sie schon zwei Kinder …* | OK。Bela 明知 Anna 不知道 | Viesel 2015 (3) [原文] |
| b | 年轻父亲对路人：*#Ich habe ja eine Tochter.* | # | Zimmermann 2011 (8a) [原文] |
| c | 对街上的陌生人：*#Ich habe ja/doch heute frei.* | # | Döring 2016 (42) [原文] |
| d | *Wir haben ja zwei Katzen.*（对新同事 / 来访者） | OK | 项目 `ja_puzzles.html` 归于 Lindner 1991、K&M 2009（经 Grosz）[未核实] |
| e | Kohl：*Wolfgang Schäuble hat ja die neuesten Umfragedaten bekanntgegeben*（作为论证的证据） | 语料实例，Döring 称"manipulative" | Döring 2016 §10.2.4 [转引项目 research_notes，其中标为原文核实] |

**哪些分析失败**

- CG 预设（Döring (55)；Repp RETRIEVE）：预测 a、d、e 都要 accommodation，却没说明为什么 b、c 不能 accommodation [我们的推导]。Döring 自己承认 discourse-initial 用法是反例（§4.1.2），所以才提出 Krifka 式读法。
- Kratzer 1999（"H 可能知道"）：a 里 Bela 知道 Anna 不知道，所以预测 a 不行，错。
- K&K 2012（"能查到"）：a 的 *p* 查不到，预测不行，错。
- Lindner / Zimmermann（无争议）：b 里父亲是权威，路人没有理由怀疑，所以第一读法预测 b 可以，错。按 Zimmermann 的第二个析取支（H 有足够证据），b 不行、对，但 a 也不行、错 [我们的推导]。
- Viesel 2015：a 中 *p* 为后续主要答案作背景，不回答 QUD → 可以；b 中 *p* 本身就是要说的事（breaking news），没有它支撑的 *q* → 不行。这是唯一同时拿下 a 和 b 的分析。Viesel 自己也说 a 这类用法"rather exceptional"。

**最小成分**：S + **Q/R**（*p* 是否回答当前问题、是否支撑另一个话语行为）+ W（H 有没有理由怀疑）。只有 S + W 不够，因为 a 和 b 在 W 上一样：*p* 都是说话人自己的事，不可争议，H 都不知道。

**v4 现状**：R2（"explanatory *ja* for undisputable new *p*"，75%）。它推出了 a，但用的机制是低 *d*，同一机制也放行 b（§4.1 探针）。把 R2 标为"Viesel 2015"是把 Viesel 没有用的机制归给了她 [弱点]（对应 flagged-patterns §9）。

**新分级预测**：在 *p* 回答 QUD 与 *p* 作为背景两种话语角色下，hearer-new *ja* 的可接受度随 *d* 变化的斜率不同。

- *p* 回答 QUD 时，*ja* 在所有 *d* 下都低；
- *p* 作背景时，*ja* 随 *d* 上升而下降（*d* 低时接近 bare）。

文献里没有这个交互的数据，见 §6。

### P2 wh 问句的回答里不能用 *ja*（*doch* 可以）

| | 例句 | 判断 | 出处 |
|---|---|---|---|
| a | Q: *Who won?* A: *#Peter hat ja gewonnen.* | # | Zimmermann 2011 (8b) [原文] |
| b | A: *Wer ist der Mann, der mit Maria gekommen ist?* B: *Das ist #ja / doch ihr Bruder.* | *ja* #，*doch* OK | Döring 2016 (43) [原文] |
| c | A: *Seit wann hast du den „Faust"?* B: *Den hast du mir doch neulich geschenkt!* | *doch* OK（回应问题的预备条件） | Egg & Zimmermann 2012 (2) [原文] |

**哪些分析失败**

- Zimmermann：回答的是问题所开出的"有争议的备选"，与 *ja* 的一致性冲突。这能推出 a，但推不出 b 里 *doch* 为什么可以。
- 纯 CG 分析：答案对提问者是新的，推出 a；但同一理由也应排除 P1a。
- Döring 对 b 的解释：A 的问题表明 A 不知道，所以 *ja* 不行；*doch* 暗示 A 本该知道。
- Viesel：*p* 回答 QUD → *ja* 直接被排除。

**最小成分**：Q（*p* 回答当前问题）+ K（*doch* 作为备选）。

**v4 现状**：没有。v4 里没有问题，也没有 *doch*。[我们的推导] 如果把"H 刚问过 ?*p*"当作关于 *x*_H 的公开信号（*x*_H ≈ .5，S 确知），v4 的 *d*·(1 − *x*_H) 只给出中等强度的挑战理由，推不出 #。所以 P2 也指向 Q，而不是更强的 W。

**新分级预测**：问题越"真"（提问者越明显不知道），*ja* 越差；修辞性或考问式问题（提问者其实知道）里，*ja* 回答应改善。文献没有这一格的数据 [未测]。

### P3 纠正语境：*ja* 让位给 *doch*

| | 例句 | 判断 | 出处 |
|---|---|---|---|
| a | A: *That's a rabbit.* B: *#Nein, das ist ja ein Hase.* | # | Zimmermann 2011 (8c) [原文] |
| b | A: *Gesüßter Mate-Tee schmeckt gut.* B: *Nein, er schmeckt (doch / #ja) scheußlich.* | *ja* # | 项目 `ja_puzzles.html` 归于 Grosz (17b–c) [未核实页码与原句] |
| c | A: *Max kommt mit in die Disko.* B: *Er ist doch krank!* | *doch* OK | Egg & Zimmermann 2012 (1) [原文] |
| d | A: *Max kommt mit in die Disko.* B: *\*Er ist doch krank, das wußte bislang aber keiner.* | *doch* 不能带全新信息 | Egg & Zimmermann 2012 (7) [原文] |

**哪些分析失败**

- 只看 H 信念的分析（包括 v4 的 *d*·(1 − *x*_H)）只能给出"挑战理由变强"，推不出 #。
- Lindner：¬*p* 已被激活，违反"没有被激活的矛盾 *q*"，推出 *ja* 不行。但这需要"激活"这个话语状态量，不是信念量。
- K&K：*ja* 要求情境正常，*doch* 要求不正常。纠正语境明显不正常，因此选 *doch*。
- Grosz：*doch* 的预设严格更强，满足时 Maximize Presupposition 排除 *ja*（转引 K&K 2012 §5）。Schlenker 2012 把 Maximize Presupposition 归约为 Gricean 推理，这正是 RSA 的备选竞争。

**最小成分**：Q（¬*p* 刚被 H 公开承诺或激活）+ K（*doch*）。v4 已经有 S 与 A，两者只能给出分级下降。

**v4 现状**：`ja_puzzles.html` 记录了一个新检验：熟悉的 S 知道 H 怀疑时，*ja* 的比例从 .159 降到 .047，bare 升高，100 组参数里 95% 推出这个方向。这个检验**不在** `phenomena_v4.py` 的 21 个现象里，也不在 `ablation_v4.csv` 里（文档说"作为 R5 补进 suite"，还没做）。

**新分级预测**：# 是选项集的效应。

- 在强迫选择里去掉 *doch*，纠正语境中 *ja* 的选择率应明显回升，但仍低于 bare（剩下的是 S 的 liability）；
- 有 *doch* 时，*ja* 接近零。

这同时检验"# = 备选竞争"和"S/A 只负责分级"。文献里没有这类操纵 [未测]。

### P4 拒绝的不对称："Woher?" 可以，"Nein" 拒不掉 *ja*

| | 例句 | 判断 | 出处 |
|---|---|---|---|
| a | A: *Maria ist nicht zu Hause, sie ist ja/doch beim Yoga.* B: *Woher soll ich das wissen? / #Nein.* | Woher OK，Nein # | Döring 2016 (41) [原文] |

Döring 的解释是：粒子在 expressive 层面起作用，"Nein" 只拒绝真值条件内容；不想 accommodation 时，拒绝必须显性。

**要说清楚的地方**：这里的 # 不是说 "Nein" 不能说，而是说 "Nein" 不能用来拒绝 *ja* 的条件。"Nein" 拒绝的是 *p*（"她不在练瑜伽"），这是可以的。

**哪些分析失败**

- T6 的严格读法（use-conditional 内容不可挑战）：预测 "Woher?" 也不行，错。use-conditional 内容可以用元层面的话语来挑战，就像 Hey-wait-a-minute 测试之于预设（von Fintel 2004）。
- 单层（at-issue）分析：预测 "Nein" 就能拒绝"你知道"，错。

**两种元层面挑战**（这是项目 W18 弱点的经验化）：

| 回应 | 针对 | T1 CG 预设 | T2 无争议（v4） | K&M / Viesel "非待议" |
|---|---|---|---|---|
| "Woher soll ich das wissen?" | "你已经知道" | H 不知道 *p* 就合适，与 *d* 无关 | 只在 *d* 高时合适 | 只在 H 想把 ?*p* 重新摆上桌时合适 |
| "Wieso, das ist doch gar nicht klar / selbstverständlich." | "你没有理由怀疑 / *p* 不该有争议" | 与 H 是否知道无关，只看 *d* | 随 *d*·(1 − *x*_H) 上升 | 随 *d* 上升 |

表里的预测都是 [我们的推导]。

**最小成分**：S（一个独立、可被挑战的对象）+ U（挑战移除这个对象但保留 *p*，即 A3）。

**v4 现状**：R1 100%，A3 100%，R4 100%；no_standing 或 box 下都是 0%。这是 standing 最干净的证据。R3（"只有不信的人说 Nein"）在 box 下也成立，不诊断任何成分。

**新分级预测**："Woher?" 的比例随 *d* 单调上升，"Nein" 只随 H 的反对程度变化（proposal X1）。按上表把挑战拆成两种之后，T1 与 T2 第一次有了可以区分的经验预测：在 *d* 低、H 不知道的格子里，T1 预测 "Woher?"，T2/v4 预测接受。**这一格就是 R2 与 R1 的分界点，最值得测。** 文献里没有关于 *ja* 拒绝方式的实验（项目 research_notes 的检索结论，我这次也没有找到）。Syrett & Koev 2015 的同位语强迫选择、Claus et al. 2017 的回应小词评分，可以作为范式模板。

### P5 冗余之谜：为什么要说已经共享的东西；为什么省掉 *ja* 会出问题

| | 例句 | 判断 | 出处 |
|---|---|---|---|
| a | *Wir haben ja gesagt, dass wir hingehen, aber brauchen wir das Auto?* | OK。*ja* 小句为后面的问题设定背景 | K&K 2012 (3) [原文] |
| b | 同一语境下省掉 *ja* | 违反"断言须为 hearer-new"的要求 | K&K 2012 §2.2.1 [原文] |
| c | 车站，新邻居牵着狗。Bela: *Das ist ja mein Hund.* Anna: *(ja und)?* Bela: (a) ∅ / (b) "我要给它买票吗？" | 没有后续时 #，有后续时 OK | Viesel 2015 (2) [原文] |
| d | *Anna hat jetzt einen Sprachkurs angefangen. Sie kommt ja aus Portugal.* vs. *# … Sie studiert ja Mathematik.* | 没有连贯关系时 # | Döring 2016 (54) [原文] |
| e | 没有 *ja* 时：*Das ist mein Hund.* — *He's cute.* | 听者把它当作主要观点 | Viesel 2015 脚注 3 [原文] |

**哪些分析失败**

- CG 预设：c 里 *p* 已经可见、已经共享，条件满足，却预测 *ja* 可以，错。Zeevat："repeating old information is not useful by itself"（转引 Viesel）。
- 无争议性：同样预测 c 可以，错。

**最小成分**：

- 一个说明"说 *p* 有什么用"的效用来源：Q/R，即 *p* 对另一个 QUD 或另一个话语行为有用；
- N（null 与 bare 作为备选），由它推出"bare 意味着 *p* 是新的"这个反预设推理。

**v4 现状**：没有，而且这是 v4 最大的结构性缺口（§4.2）。v4 里 *ja* 被接受时对 H 信度的效应与 bare 完全相同（`response_effects` 中 *ja* 的 accept 和 challenge_standing 都只汇聚内容），standing 只带来风险，不带来收益。所以 *ja* 只能靠 cost_ja < cost_bare 胜过 bare。E3 推出的"*ja* 意味着 S 认为 H 同意"是选择效应：*ja* 有风险，所以只有认定 H 同意的 S 才用。这不是 *ja* 的正面功能。

**怎样补最省**：两条路，二选一 [待定]。

1. **QUD 相对的信息效用**。S 的效用相对于当前 QUD 计算（RSA 里 QUD 的标准做法，Kao et al. 2014）。对已知 *p* 用 bare，会被 H 理解为 S 以为 H 不知道，即 S 对 H 的模型有误，也就是 E3 的反面。这样 *ja* 的收益就是"避免被误读为告知"。
2. **把 E3 的读数放进 S 的效用**。S 在乎 H 推断出的"S 认为我同意"。这只需要把已有的量用作效用，不新增机制，但要说明为什么 S 在乎它（积极礼貌，Brown & Levinson 1987）。

**新分级预测**：在 H 明显已知 *p* 的语境里，bare 的可接受度低于 *ja*，并且 bare 会提高"S 以为我不知道"的评分。这个差距随 H 已知的确定程度单调变大。文献有 K&K 的判断，没有数据 [未测]。

### P6 话语关系：*ja* 偏好背景和证据性卫星

| | 发现 | 出处 |
|---|---|---|
| a | 强迫选择（N = 48，JA/DOCH/SCHON 三选一）。Background：*ja* .652，*doch* .233；Justify：*ja* .296，*doch* .457 | Döring 2016 Table 9.1 [原文]；Döring & Repp 2019 发表版 [书目原文] |
| b | 可接受度（N = 92，Prolific，7 点量表）。带小词时，Circumstance 和 Condition 显著低于 Evidence 和 Justify；*ja* 几乎只出现在卫星里 | Seemann & Scheffler 2025 Exp 1 [原文] |
| c | 强迫选择连接词（N = 100）。*ja* 把因果连接词 *deshalb* 的选择率从 6.99% 提到 17.34% | Seemann & Scheffler 2025 Exp 2 [转引项目 research_notes；摘要原文] |
| d | *Die Schere ist ja rund. Trotzdem ist sie für Kinder ungeeignet.* 让步关系 OK，所以关系不是"*p* 默认蕴涵 *q*" | Viesel 2015 (6) [原文] |

**张力**：a 说 *ja* 相对偏好 Background，b、c 说 *ja* 是因果关系的信号。两者都是相对比较（a 是与 *doch* 比，b 是与非因果关系比），不算直接矛盾；但"*ja* 的典型关系是什么"在文献里没有定论。

**最小成分**：R。v4 的文档字符串明确说 support relation"对所有 marker 一样，所以省略"。a、b 说明这个前提不成立：对 *ja* 和 *doch*，关系不一样。

**v4 现状**：没有。C2（*ja* 和 *bek* 透露更强的目的）在某种意义上是 R 的影子：*ja* 用在为建议作理由的 *p* 上。

**新分级预测**：*ja* 作用在卫星 *p* 上，应该提高对核心 *q*（建议）的采纳，而不仅是对 *p* 的采纳。这就是 Döring 的"manipulative"机制，项目已有的 Exp 1 设计可以测（*p* 之后接建议 A）。

### P7 可感知 / 惊讶的 *ja*

| | 例句 | 出处 |
|---|---|---|
| a | *Oh, da ist { ja / doch } der Peter!*（"realizing the obvious"） | K&K 2012 (7) [原文] |
| b | *Du bist ja wieder zurück!*（感叹语调） | Zimmermann 2011 (39) [原文] |
| c | *Du hast ja richtig viel abgenommen!* | Döring 2016 (47) [原文] |
| d | *Da ist ja ein Zeppelin!* | 项目 `ja_puzzles.html`，出处 [未核实] |

**puzzle**：*p* 对 S 自己也是新的，不可能在 CG 里。

**各家处理**

- Döring：意义相同，只是证据是当前情境里的视觉证据（脚注 1）。
- K&K："能查到"包括"就在周围"。
- Zimmermann：惊讶来自感叹语调，粒子只是辅助。

**哪些分析失败**：CG 预设和 Karagjosova 的活跃共同知识，除非另加例外。

**最小成分**：W 的另一个维度：H 是否**能直接获得**关于 *p* 的证据（知觉通道）。这与"有没有理由怀疑"不同。

**v4 现状**：proposal 说"部分，并入 A1 的无争议"。其实 v4 没有这个量；把它并入低 *d* 会与 P1b 冲突（路人也"无理由怀疑"）。

**新分级预测**：同样的 *Da ist ja ein Zeppelin!*，H 在场且看得见时最好，H 在电话另一头时变差，而且变差的程度与 *d* 无关。这能把"能查到"（K&K）和"无理由怀疑"（Lindner/v4）分开 [未测]。

### P8 句类：疑问、祈使、施为情态

| | 例句 | 判断 | 出处 |
|---|---|---|---|
| a | *\*Hat er { ja / doch } angerufen?* | * | K&K 2012 (10)，引 Thurmair 1989 [原文] |
| b | *\*Ruf ihn ja an!* vs. *Ruf ihn doch an!* | *ja* *，*doch* OK | K&K 2012 (11)–(12) [原文] |
| c | *Du kannst ja zum Arzt gehen.*（只有描述性读法）vs. *Du kannst doch zum Arzt gehen.* | — | K&K 2012 (5)–(6) [原文] |
| d | *ja* 出现在带 *schon* 的修辞性 wh 问句中 | 语料中有；两个可接受度实验里强烈不被偏好 | Viesel & Freitag 2019 [摘要原文] |

**分析**：K&K 由 normality 推出 *ja* 与祈使句预设矛盾。Zimmermann：问句开出备选，与一致性冲突。

**最小成分**：F（言语行为）+ 一个决策问题。对我们的范围来说代价太大。a 的疑问句禁令可以由 Q 顺带推出：问句把 ?*p* 摆上桌，*ja* 说 ?*p* 不是待议问题 [我们的推导]。

**v4 现状**：没有，建议不做。

### P9 嵌入

| | 例句 | 判断 | 出处 |
|---|---|---|---|
| a | *Tom bedauert/glaubt, dass es (\*ja) Erdbeeren gibt* vs. *Tom erinnerte Ulf, dass es ja Erdbeeren gäbe* | 只能在 verba dicendi 下嵌入 | Zimmermann 2011 (30) [原文] |
| b | *Jeder von den Arbeitern hat seinen Job verloren, weil er (\*ja) in der Gewerkschaft war.* | Kratzer：*；Kaufmann 2004：若全体工人都在工会是共同知识则 OK | Zimmermann 2011 (29) [原文]；Kaufmann 2004 [转引] |
| c | *Mit Herrn K. bekommt die Firma einen Angestellten, der ja immer pünktlich ist.*（限制性关系从句）；weil 从句里的约束代词 | 网络语料中有 | Viesel 2015 (11) [原文] |
| d | AP 内部、DP 内部的 *ja* | — | Viesel 2016；Trotzke 2016 [书目原文] |
| e | *ziemlich sicher, dass ich ja …* | — | 项目 `ja_puzzles.html` 归于 Grosz (22) [未核实] |

**最小成分**：E（视角、嵌入）。不建议做。这是判断冲突最明显的一块（§5）。

### P10 社会意义：积极礼貌与操纵

- Brown & Levinson 1987：把"presuppose/raise/assert common ground"列为积极礼貌策略 [书目原文；策略名转引项目文档]。
- Döring 2016 §10.2.4：语料中的"manipulative"用法，即 S 明知 H 不共享仍声称共享，使证据难以反驳。只见于 *ja*/*doch*/*eben*/*halt*，不见于 *wohl*/*schon* [转引项目 research_notes，其中标为原文核实]。
- K&K 2012：两个粒子都可能听起来"derogatory or reassuring" [原文]。

**最小对立**：同一句 *Der Klimawandel wird ja durch menschliche Aktivitäten verursacht*，熟人说听起来是"咱们一边"，陌生的说服者说听起来是推销。

**最小成分**：S + A + I（v4 lesion：E3 完整版 99%，拿掉任一成分即 0%；C2 拿掉 I 即 0%）。

**唯一的实验旁证**：Härtl & Thimm 2023 的反讽评分里，*ja* 不影响感知到的伪装，*aber* 影响 [摘要原文]。与社会意义没有直接关系，但说明 *ja* 的评分效应可能小。

**新分级预测**："S 认为我和他想法一样"的评分随熟悉度上升；"S 想说服我"的评分随 *d* × *ja* 上升（C2 与 E3 的交叉）。没有数据 [未测]。

### P11 锚点：*ja* / *bekanntlich* / *soviel ich weiß* / *wohl*

- *wohl* 削弱承诺：*Max ist wohl auf See. Oder er ist zuhause* 一致；*ja*、*doch* 版本不一致（Zimmermann 2011 (28) [原文]）。*soviel ich weiß* 应与 *wohl* 同类（只涉及 S 自己的证据），但没有形式分析 [未核实：检索无结果]。
- *bekanntlich*：DWDS 释义"wie jeder weiß"；IDS grammis 归为"evidenzbetonend-assertive"句副词（转引项目 research_notes）。没有形式分析，没有可否认性测试。
- 锚点作为词汇参数的先例：Kroll & Roberts 2019 认为 *of course* 在语义上只相对于说话人，指向听者的效果来自一般推理 [摘要原文]。

**最小成分**：S 的锚点参数（H / 公众 / S 自己）。

**v4 现状**：R4 100%，C5 61%，Exp 1–2 的 8 个效应里 7 个。产出交互没推出来（24%）。

**新分级预测**：*bekanntlich* 可以直接否认（"Das ist gar nicht bekannt"），*ja* 不能；H 自己的信度对挑战 *ja* 的影响大于对挑战 *bek* 的影响（R4）[未测]。

### P12 粒子组合与语序：*ja doch*、*ja > doch > wohl*

- *Kathrina hat ja doch wohl St. Louis verschont* OK；*\*… doch ja / wohl ja …*（Zimmermann 2011 (44)–(47) [原文]）。
- Müller 2016、2017/2018：组合的可接受度研究 + 语料，提出话语结构的象似性解释 [书目原文]。
- Lindner 1991 的标题本身就是 *Wir sind ja doch alte Bekannte*。

**puzzle**：*ja*（无争议）和 *doch*（有对立）能共现，为什么不矛盾？

**最小成分**：组合语义 + Q。不建议做。

### P13 重读的 JA 与 DOCH（边界）

- *Ich will JA keine Beschwerden hören*（K&K (1)）；*DOCH* = *doch* + verum focus（Egg & Zimmermann 2012 [原文]，承 Gutzmann 2010 对 JA 的分析 [转引]）。
- 这是另一个词项或另一种信息结构配置，明确排除在范围之外。

### P14 通过 accommodation 说服

- Thoma, Becker & Kißler 2023：三个实验表明，预设触发词（*auch*、*wieder*、事实动词）在内容需要 accommodation 时比断言更有说服力，眼动结果支持 accommodation 是来源 [摘要原文]。不涉及 *ja*。
- Döring 2016 §8.3："Just like in the case of presuppositions, this inferred information is difficult to reject"（转引项目 research_notes）。
- Viesel 2015 脚注 5 反对把 *ja* 的内容当作 accommodation [原文]。这与 Döring 的"accommodate or reject"相冲突，见 §5。

**最小成分**：U（接受 standing 对象 → H 承诺 *p*）+ I。

**v4 现状**：C3/C4 是 *bek* 版本；*ja* 对 bare 的采纳差没有单独的现象。

**新分级预测**：*ja* 的采纳优势在 H 不知道 *p* 时最大，在 H 已知时最小（项目 research_notes 已提出）[未测]。

---

## 4 对 v4 的两个探针

运行环境：`modeling/mentalist_cg/`，conda 环境 RSArg。系统 python 的 numpy/scipy 不兼容，项目的默认 python 跑不起来 [待定：在 README 写明环境]。代码没有改动，只跑了以下两个片段。

### 4.1 hearer-new、不可争议的 *p*（P1b 的 *Ich habe ja eine Tochter*）

默认参数，陌生人语境（local_mean .6，acceptance .75），S 信度 .85，在 *g* 和 *o* 上平均：

| *d* | null | bare | sviw | *ja* | bek | *x*_H = .45 时 *ja* 的回应（接受 / Nein / Woher） |
|---|---|---|---|---|---|---|
| .05 | .230 | .273 | .141 | .215 | .141 | .67 / .20 / .13 |
| .30 | .267 | .317 | .164 | .149 | .102 | .57 / .17 / .26 |
| .60 | .298 | .354 | .183 | .091 | .074 | .40 / .12 / .48 |
| .90 | .317 | .376 | .195 | .054 | .059 | .22 / .07 / .71 |

**读法**：

- *d* 低时，*ja* 几乎和 bare 一样可用。v4 因此把 P1a（Cedrick，OK）和 P1b（女儿，#）看成同一格。
- *d* 的效应方向和 "Woher?" 的上升都正确（R1、R2）。

### 4.2 *ja* 有没有正面价值

熟人、知道 H 相信 *p*（familiarity 20，*o* = .95，local_mean .85），S 信度 .85。这是 *ja* 最该胜出的格子。

- 默认参数：*ja* .159 < bare .278。
- 100 组 `sample_params` 随机参数：*ja* > bare 的 20 组，**全部**满足 cost_ja < cost_bare。

**读法**：v4 里 *ja* 相对 bare 的优势只能来自 cost 参数，也就是项目的简约原则要避免的那种规定 [弱点]；补法见 P5。

---

## 5 文献中判断冲突的地方

| # | 冲突 | 一方 | 另一方 | 对模型的含义 |
|---|---|---|---|---|
| K1 | hearer-new *ja* | 不行：*#Ich habe ja eine Tochter*（Zimmermann (8a)）；*#Ich habe ja heute frei*（Döring (42)）；CG 预设（Döring (55)，Repp） | 可以：Cedrick（Viesel (3)）；Krifka 式"anyway"读法（Döring §4.1.2）；"manipulative"用法（Döring 第 10 章） | 冲突的轴不是 H 的知识，而是 *p* 的话语角色 → 需要 Q/R |
| K2 | 嵌入 | 只能在 verba dicendi 下（Zimmermann 2011；Kratzer 1999；Thurmair 1989） | 量化约束下可以（Kaufmann 2004）；限制性关系从句、weil 从句（Viesel 2015 语料）；AP、DP 内部（Viesel 2016；Trotzke 2016） | 不做嵌入；但不要把"*ja* 不能嵌入"写成事实 |
| K3 | 疑问句 | 全面排除（Thurmair；Zimmermann (35)；K&K (10)） | 修辞性 wh 问句中有（Viesel & Freitag 2019；实验中强烈不被偏好） | 也是分级的；Q 可以推出"修辞问句（不开放问题）中好一些" |
| K4 | 意义类型和 accommodation | 预设或定义条件，hearer-new 时 accommodation（Döring；K&K；Grosz） | 不是预设，不需要 accommodation，*p* 被"不经讨论"加入 CG（Viesel 脚注 5；Zeevat 2006、Hinterhölzl & Krifka 2013 [转引 Viesel]） | 对 RSA 来说这是同一件事的两种描述，经验差别在于 H 是否被承诺：v4 的 D5 站在 Krifka/Döring §4.1.2 一边 |
| K5 | *ja* 的典型话语关系 | Background（Döring & Repp：Background .652 > Justify .296） | 因果 / 证据（Seemann & Scheffler：*ja* 提高 *deshalb*）；让步也可以（Viesel (6)） | R 不能写成"*p* 蕴涵 *q*"，只能写成"*p* 为另一个行为提供理由"（Viesel (8)） |
| K6 | *doch* 带新信息 | 不行（Egg & Zimmermann (7)） | 叙事中可以（Egg & Zimmermann (11)；Grass 引文 (10)） | 加入 *doch* 时，不能用 CG 成员作为硬条件 |
| K7 | 惊讶读法的来源 | 粒子意义本身，只是证据为视觉（Döring 脚注 1；K&K） | 来自感叹语调，粒子只是辅助（Zimmermann §4.1） | 若取后者，P7 不是 *ja* 的 puzzle；可用书面 vs. 有声刺激区分 |
| K8 | *ja* 对 H 的要求有多强 | H 知道（Döring；Repp；Gutzmann） | H 可能知道（Kratzer）；不是待议（K&M）；无要求（Viesel） | 这正是 T1–T3 的分界；P4 的两种挑战可以区分 |

还有一个元层面的问题：几乎所有 # 判断都来自作者内省，而且是单个构造例句 [弱点]。唯一系统收集判断的是 Döring & Repp（强迫选择）、Seemann & Scheffler（7 点量表）、Viesel & Freitag（可接受度）和 Müller（组合）。

---

## 6 没有实验检验过的 puzzle：我们实验的机会

下表"现状"一栏综合了本次的 Crossref 和网页检索，以及项目 research_notes 里两次检索的结论。

| puzzle | 现状 | 我们能做的最小设计 | 区分什么 |
|---|---|---|---|
| P4 拒绝方式（Woher / 不是显然的 / Nein / 接受） | 无实验 | 强迫选择或四个归一化滑条 × *d*（低 / 高）× H 状态（知道 / 不知道 / 怀疑），marker ∈ {bare, *ja*, *bek*} | T1 vs. T2 vs. K&M；*ja* vs. *bek* 的锚点 |
| P1 hearer-new *ja* × 话语角色 | 只有内省判断 | 2（*p* 回答 QUD / *p* 作背景）× 2（*d*）× marker 的可接受度或产出选择 | 是否需要 Q/R |
| P3 # 是否为选项集效应 | 无 | 纠正语境中强迫选择，选项集含或不含 *doch* | 竞争 vs. 词汇禁令 |
| P5 已知 *p* 用 bare 的代价 | 只有 K&K 的判断 | H 已知 *p* 的语境，bare vs. *ja*；DV："S 以为我不知道吗？" | *ja* 的正面价值从哪里来 |
| P7 知觉通道 | 无 | *Da ist ja …* 在面对面 vs. 电话语境 | "能查到" vs. "无理由怀疑" |
| P11 *bekanntlich* 的可否认性 | 无 | 与 P4 同一个任务，加回应 "Das ist gar nicht bekannt" | 锚点 |
| P10 社会意义 | 无 | 评分："S 觉得你和他想法一样吗？""S 想说服你吗？" | E3、C2 |
| P14 *ja* vs. bare 的说服 | 无（Thoma et al. 2023 只有预设触发词） | 前后测采纳，H 新 / 旧 × marker | U 的承诺效应 |

处理层面：Dörre, Czypionka, Trotzke & Bayer 2018 用自定步速阅读比较了模态小词与其非小词对应词（如 *bloß*），发现 not-at-issue 读法有处理差异，且受两种读法相对频率的影响 [摘要原文]；Dörre & Trotzke 2019 比较了 wh 问句中的焦点小词与模态小词 [书目原文]。我没有找到专门针对 *ja* 的 ERP 或眼动研究（检索为负）。Yates, van Tiel, de Swart & Bary 2026（*Open Mind*）用 fEMG 测传闻对说话人承诺的影响 [书目原文]，可以作为测承诺的范式参考，但不涉及 *ja*。

---

## 7 排序

打分：H = 高，M = 中，L = 低。三列分别是：(i) 对成分的诊断价值，即 lesion 能否把它推掉、或者它独占一个成分；(ii) 现在就能做的可行性，即 v4 能算、或者只加一个成分；(iii) 新预测的新颖度。

| 排名 | puzzle | (i) 诊断 | (ii) 可行 | (iii) 新颖 | 理由 |
|---|---|---|---|---|---|
| 1 | P4 拒绝不对称（拆成两种挑战） | H：S 独占；分开 T1/T2/K&M | H：v4 直接能算，只需再分一种回应 | H：无实验 | 最便宜、最干净的 standing 证据；与 R2 的分界点就是关键实验点 |
| 2 | P1 × P2 hearer-new *ja* × 话语角色 | H：只有 Q/R 能分开 Cedrick 与女儿 | M：要加 Q | H | 同时暴露 v4 的 R2 归因问题 |
| 3 | P5 冗余 / bare 的反推理 | H：决定 *ja* 有没有正面价值 | M：两种补法都只改效用 | H | v4 结构性缺口；不补就要靠 cost |
| 4 | P3 纠正 + *doch* 竞争 | H：K 独占，并解释 # | M：要加 Q 与 *doch* | H：选项集操纵 | 回答"# vs. 分级"这个 [弱点] |
| 5 | P10 社会意义 | H：S + A + I 全要 | H：已推出 | H：无数据 | 已是 outline 案例 2；缺的只是评分数据 |
| 6 | P11 锚点 | M | H | M：部分已有 Exp 1–2 | 产出交互未推出，宜写成检验 |
| 7 | P7 知觉 | M：区分 W 的两个维度 | M | H | 便宜的附加条件 |
| 8 | P6 话语关系 | M：R | L：已有数据，但需要 R 和论证结构 | M：已有实验 | 适合做拟合，不适合做 PoC |
| 9 | P14 说服 | M | M | M | 与 Exp 设计合并 |
| 10 | P8 句类、P9 嵌入、P12 组合、P13 重读 | L（对我们） | L | L | 放进 discussion 或排除 |

**PoC 的推荐顺序**：P4（现在就能跑）→ P5（只改效用）→ 加 Q 后一次跑 P1/P2/P3。第三步是对"QUD 一个机制拿下多个 puzzle"的检验：加了 Q 之后，如果只能拿下一个 puzzle，就不该加。

---

## 8 最小成分集，以及没有 puzzle 支撑的成分

### 8.1 前五个 puzzle 推出的最小集

| 成分 | 由哪些 puzzle 独占支撑 | 备注 |
|---|---|---|
| S standing（可挑战的独立对象，锚定在 H 的认识状态上） | P4，P11 | 锚点作为词汇参数 |
| U CG 更新（挑战移除该对象，保留 *p*；接受使 H 承诺） | P4（A3），P14 | |
| I 说话人推理 | P10（C2、E3） | |
| N null + bare 备选 | P5 | v4 已有 |
| **Q** QUD / 公开承诺（*p* 是否回答当前问题；¬*p* 是否被 H 公开承诺） | P1，P2，P3，P5，P8a | **唯一需要新增的成分**。按 Roberts 2012 / Farkas & Bruce 2010 的桌面结构，Q 不是手写的类别变量，可以由话语历史计算 |
| **K** *doch* 作为备选（用 Rojas-Esponda 2014 的 QUD 定义，不另加机制） | P2b，P3 | 依赖 Q；Q 一旦加上，增加的代价很小 |
| W′ H 的证据通道（能否查到或看见），与 *d* 分开 | P7 | 可以作为 item 层面的世界知识先验，接到 proposal §4 的 LLM 层 |

R（话语关系）可以先当作 Q 的一个特例：*p* 不回答当前 QUD，但回答"为什么 S 做了下一个行为"这个隐含问题（Viesel (8) 的"*p* explains *q*"）[我们的推导]。只有 P6 的分级数据要求把 R 单独参数化。**[待定]** R 是并入 Q，还是单列？

### 8.2 没有被任何 *ja* puzzle 支撑的成分（候选移除或降级）

| 成分 | 现在由什么支撑 | 判断 |
|---|---|---|
| *bekanntlich* 的公众汇聚（G3：`established_given_own`，权重 1 − *d*；`public_weight`） | R4、C3、C4、C5，都是 *bek* 现象或我们自己的 Exp 1 | 文献里没有 puzzle；保留只为 *bek*，论文里应标为"我们的扩展" |
| `correction_owed`、`blame` 读数 | A1（Lauer 2013，hedge 文献）、A2（我们的预测） | *ja* 文献里没有 puzzle；A2 在 no_standing 下也是 100%，诊断力弱 |
| `public_record` / E1a、E1b | Prentice & Miller；Kelman | outline 已降到 discussion；E1a 在 box 下也成立 |
| accountability 本身 | P2/P3（community/personal CG）、A1、E1b、E3 | *ja* 文献内部只有 P10 用到它。它和"S 预判 H 的回应"都对同一个挑战计价，有双重计价的嫌疑 [弱点]。建议做一次检验：把 liability 并入回应预判（用 challenge_cost 替代 response_cost），看 E3、P2、P3 是否还在 |
| self-sampling（P1 false consensus） | Ross 1977 | 一般心理学，不是 *ja* 的 puzzle；但成本低，留下 |
| claim_strength | C1 | 是参数，不是成分 |

### 8.3 不建议加的成分

- E（嵌入）、F（句类）：文献判断本身冲突（K2、K3），而且需要的机制与 commitment RSA 正交。
- 粒子组合（P12）：需要组合语义。
- 重读的 JA/DOCH（P13）：需要信息结构和韵律。

---

## 9 [待定] 与 [弱点] 汇总

**[待定]**

1. T 空间是否补上"H 能查到"（K&K）和"H 可能知道"（Kratzer）这两档？它们是 P1 和 P7 的分界。
2. P5 的补法：QUD 相对的信息效用，还是把 E3 的"presumed"放进 S 的效用？前者与 Q 共用机制，后者不加机制但要额外论证。
3. R 并入 Q 还是单列？
4. 把 # 映射到 RSA：用 S1(u | c) / max_u′ S1(u′ | c) 这类相对量，还是在强迫选择任务里直接比较？这决定 P3 的实验怎么做。
5. 两种元层面挑战（"Woher?" vs. "nicht klar"）是否都进入 `RESPONSES`？要进入，`standing_warrant` 就要拆成两个对象。
6. R2 的出处标签改成"low-disputability *ja*（我们的预测）"，把 Viesel 的 Cedrick 例移到 P1×P2 的 QUD 扩展下。
7. 纠正语境检验（.159 → .047，95%）补进 `phenomena_v4.py` 作为 R5，并跑 ablation。

**[弱点]**

1. v4 的 R2 用低 *d* 推出 Viesel 的例子，而 Viesel 的论证靠话语角色；同一机制放行 Zimmermann 的 #（§4.1）。
2. *ja* 胜过 bare 只能靠 cost_ja < cost_bare（§4.2）。
3. 拒绝不对称里的 # 只表示"Nein 不能拒绝 *ja* 的条件"，不是"Nein 不能说"。论文要把这点说清楚，否则 R1 的表述会被挑。
4. 多数 # 是作者内省的单个例句；P1d（两只猫）、P3b（Mate-Tee）、P7d（Zeppelin）、P9e 的原始出处本次没有核实。
5. accountability 与回应预判可能双重计价（§8.2）。
6. Kratzer & Matthewson 2009 只是讲义，所有内容都是转引；Jacobs 1991、Lindner 1991 的具体条件也是转引。写进论文前要读原文。

---

## 参考文献

DOI 栏列出 Crossref 或出版方页面核实过的号；没有 DOI 的给 URL。

**ja、doch 与相关粒子**

| 文献 | 出处 | DOI / URL | 本次核实 |
|---|---|---|---|
| Bross, F. 2012. German modal particles and the common ground. | *Helikon* 2: 182–209 | — | 部分（只见到引文） |
| Döring, S. 2013. Modal particles and context shift. | In Gutzmann & Gärtner (eds.), *Beyond Expressives*, Brill | 10.1163/9789004183988_004 | 书目 |
| Döring, S. 2016. *Modal particles, discourse structure and common ground management: Theoretical and empirical aspects.* | 博士论文，HU Berlin | https://edoc.hu-berlin.de/18452/20218 | 原文（§4.1，第 9 章） |
| Döring, S. & Repp, S. 2019. The modal particles *ja* and *doch* and their interaction with discourse structure: Corpus and experimental evidence. | In *Experiments in Focus*, De Gruyter: 17–56 | 10.1515/9783110623093-002 | 书目 |
| Dörre, L., Czypionka, A., Trotzke, A. & Bayer, J. 2018. The processing of German modal particles and their counterparts. | *Linguistische Berichte* 255: 58–91 | 10.46771/2366077500255_2 | 书目 + 摘要 |
| Dörre, L. & Trotzke, A. 2019. The processing of secondary meaning: An experimental comparison of focus and modal particles in wh-questions. | In *Secondary Content*, Brill | 10.1163/9789004393127_007 | 书目 |
| Egg, M. 2013. Discourse particles, common ground, and felicity conditions. | In *Beyond Expressives*, Brill | 10.1163/9789004183988_005 | 书目 |
| Egg, M. & Zimmermann, M. 2012. Stressed out! Accented discourse particles: The case of 'doch'. | *Proceedings of SuB* 16: 225–238 | https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/view/422 | 原文 |
| Grosz, P. G. 2014. Optative markers as communicative cues. | *Natural Language Semantics* 22: 89–115 | 10.1007/s11050-013-9101-1 | 书目 |
| Grosz, P. G. 2020. Discourse particles. | In *The Wiley Blackwell Companion to Semantics* | 10.1002/9781118788516.sem047 | 书目；内容转引 |
| Gutzmann, D. 2015. *Use-Conditional Meaning.* | OUP | 10.1093/acprof:oso/9780198723820.001.0001 | 书目 |
| Gutzmann, D. 2016. Modal particles ≠ modal particles (= modal particles). | In Bayer & Struckmeier (eds.), *Discourse Particles*, De Gruyter | 10.1515/9783110497151-007 | 书目 |
| Gutzmann, D. 2009 / 2010 | 2009 的 use-conditional 条件转引 Viesel 2015；2010 "Betonte Modalpartikeln und Verumfokus" 转引 Egg & Zimmermann 2012 | — | 未核实 |
| Härtl, H. & Thimm, J. 2023. Modal particles in ironic utterances. | *Pragmatics* | 10.1075/prag.22035.har | 书目 + 摘要 |
| Jacobs, J. 1991. On the semantics of modal particles. | In Abraham (ed.), *Discourse Particles*, Benjamins: 141–162 | 10.1075/pbns.12.06jac | 书目；内容转引 |
| Karagjosova, E. 2003. Modal particles and the common ground. | Benjamins（P&B NS 114） | 10.1075/pbns.114.19kar | 书目 |
| Karagjosova, E. 2004. *The Meaning and Function of German Modal Particles.* | Saarbrücken Dissertations / DFKI | — | 未核实 |
| Kaufmann, M. & Kaufmann, S. 2012. Epistemic particles and performativity. | *Proceedings of SALT* 22: 208–225 | 10.3765/salt.v22i0.2635 | 原文 |
| Kaufmann, S. 2004. A modal analysis of expressive meaning: German *ja* under quantifiers. | 转引 Zimmermann 2011 | — | 未核实 |
| Kratzer, A. 1999. Beyond "Ouch" and "Oops": How descriptive and expressive meaning interact. | Cornell conference 讲义 | https://semanticsarchive.net/Archive/WEwNGUyO/ | 链接；公式转引 Zimmermann |
| Kratzer, A. & Matthewson, L. 2009. Anatomy of two discourse particles. | SULA 5 讲义 | — | 未核实（见于 Egg & Zimmermann 2012 的参考文献） |
| Lindner, K. 1991. 'Wir sind ja doch alte Bekannte': The use of German *ja* and *doch* as modal particles. | In Abraham (ed.), Benjamins | 10.1075/pbns.12.07lin | 书目；内容转引 |
| Müller, S. 2014. *Modalpartikeln.* | Heidelberg: Winter | — | 书目（经书评） |
| Müller, S. 2016. Combining *ja* and *doch*: A case of discourse structural iconicity. | In *Discourse Particles*, De Gruyter | 10.1515/9783110497151-009 | 书目 |
| Müller, S. 2017/2018. *Distribution und Interpretation von Modalpartikel-Kombinationen.* | Language Science Press | 10.5281/zenodo.1244028（出版方页面） | 书目 |
| Repp, S. 2013. Common ground management: Modal particles, illocutionary negation and verum. | In *Beyond Expressives*, Brill: 231–274 | 10.1163/9789004183988_008 | 书目；内容转引 |
| Rojas-Esponda, T. 2014. A QUD account of German *doch*. | *Proceedings of SuB* 18: 359–376 | https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/view/322 | 书目 + 摘要 |
| Seemann, H. & Scheffler, T. 2025. German modal particles as discourse signals. | *Dialogue & Discourse* 16(1): 1–30 | 10.5210/dad.2025.101 | 原文 |
| Thurmair, M. 1989. *Modalpartikeln und ihre Kombinationen.* | Tübingen: Niemeyer | 10.1515/9783111354569 | 书目；内容转引 |
| Trotzke, A. 2016. DP-internal modal particles: A case study of German *ja*. | *Studia Linguistica* | 10.1111/stul.12052 | 书目 |
| Viesel, Y. 2015. Discourse structure and syntactic embedding: The German discourse particle *ja*. | *Proceedings of the 20th Amsterdam Colloquium*: 418–427 | 10.53437/afbmxx94 | 原文 |
| Viesel, Y. 2016. Discourse particles "embedded": German *ja* in adjectival phrases. | In *Discourse Particles*, De Gruyter | 10.1515/9783110497151-008 | 书目 |
| Viesel, Y. & Freitag, C. 2019. *Wer kann denn schon ja sagen?* Natural and experimental data on German discourse particles in rhetorical questions. | *Zeitschrift für Sprachwissenschaft* 38(2): 243–298 | 10.1515/zfs-2019-2003 | 书目 + 摘要 |
| Zeevat, H. 2004. Particles: Presupposition triggers, context markers or speech act markers. | In *Optimality Theory and Pragmatics*, Palgrave | 10.1057/9780230501409_5 | 书目 |
| Zimmermann, M. 2011. Discourse particles. | In Maienborn, von Heusinger & Portner (eds.), *Semantics* (HSK 33.2), De Gruyter: 2012–2038 | 10.1515/9783110255072.2012 | 原文 |

**方法、理论背景与对照**

| 文献 | 出处 | DOI / URL | 本次核实 |
|---|---|---|---|
| Brown, P. & Levinson, S. 1987. *Politeness.* | CUP | 10.1017/cbo9780511813085 | 书目 |
| Claus, B., Meijer, A. M., Repp, S. & Krifka, M. 2017. Puzzling response particles: An experimental study on the German answering system. | *Semantics & Pragmatics* 10 | 10.3765/sp.10.19 | 书目 |
| Farkas, D. & Bruce, K. 2010. On reacting to assertions and polar questions. | *Journal of Semantics* 27 | 10.1093/jos/ffp010 | 书目 |
| von Fintel, K. 2004. Would you believe it? The King of France is back! | In *Descriptions and Beyond*, OUP | 10.1093/oso/9780199270514.003.009 | 书目 |
| Geurts, B. 2019. Communication as commitment sharing. | *Theoretical Linguistics* 45 | 10.1515/tl-2019-0001 | 书目 |
| Krifka, M. 2015. Bias in commitment space semantics. | *Proceedings of SALT* 25: 328–345 | 10.3765/salt.v25i0.3078 | 书目 |
| Kroll, M. & Roberts, T. 2019. Stating the obvious: *Of course* as a focus-sensitive marker of uncontroversiality. | *Proceedings of SuB* 23(2): 37–54 | 10.18148/sub/2019.v23i2.597 | 出版方页面 |
| Potts, C. 2005. *The Logic of Conventional Implicatures.* | OUP | 10.1093/acprof:oso/9780199273829.001.0001 | 书目 |
| Roberts, C. 2012. Information structure in discourse. | *Semantics & Pragmatics* 5 | 10.3765/sp.5.6 | 书目 |
| Schlenker, P. 2012. Maximize Presupposition and Gricean reasoning. | *Natural Language Semantics* 20 | 10.1007/s11050-012-9085-2 | 书目 |
| Syrett, K. & Koev, T. 2015. Experimental evidence for the truth conditional contribution and shifting information status of appositives. | *Journal of Semantics* 32 | 10.1093/jos/ffu007 | 书目 |
| Thoma, D., Becker, K. & Kißler, A. 2023. Presuppositions are more persuasive than assertions if addressees accommodate them. | *Applied Psycholinguistics* 44 | 10.1017/s0142716423000292 | 书目 + 摘要 |
| Tonhauser, J., Beaver, D., Roberts, C. & Simons, M. 2013. Toward a taxonomy of projective content. | *Language* 89 | 10.1353/lan.2013.0001 | 书目 |
| Yates, S., van Tiel, B., de Swart, H. & Bary, C. 2026. The effect of hearsay on speaker commitment: An fEMG study. | *Open Mind* | 10.1162/opmi.a.382 | 书目 |
| Kao, J. et al. 2014；Qing, Goodman & Lassiter 2016 | 见项目 `references.bib` | — | 本次未核实 |
