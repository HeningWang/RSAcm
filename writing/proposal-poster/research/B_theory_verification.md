# 路线 B 报告核查（B_theory.md）

核查日期：2026-11-27。方法：
- 读 `commitment_v4.py`、`phenomena_v4.py`、`B_theory_code/theory_space.py`、`oed.py`、两个 csv；
- 用 RSArg 环境、种子 7、100 组参数重跑 `theory_space.py`，结果与 `theory_table.csv` 逐字相同；
- 用 Crossref 查了 22 个 DOI；
- 下载 Viesel (2015) 与 K&K (2012) 原文 PDF 核对引文。Zimmermann (2011) 与 Döring (2016) 没拿到原文，其中的例句编号无法核对。

## 逐条判定

1. **削弱**。v4 里 `standing_warrant(params, ctx, JA)` 确实是唯一的 standing 入口，代码与报告一致。但"八种分析只在 *w*<sub>T</sub> 上不同"与报告自己的说明相矛盾：J6 要加 `silence_commits`/`hearer_source`；J7 要加对象、反应和 `relation` 字段；J8（T6）改的是 `response_policy_all`；J2 依赖 S 关于 H 的信号 *o*<sub>S</sub>，不是 (*x*<sub>H</sub>, *d*, …) 的函数。真正只差 warrant 的是 T0/T1/T2/T3/T5。
2. **成立，计数有误**。原型确实 monkeypatch 了 T0/T1/T2/T3/T5/T6，跑了 19+5 个现象（跳过 E1a/E1b）× 100 组 × 3 种 CG，重跑可复现。但 §0 写"21+5"，§7 写"全部 26 个可计算现象"，实际跑的是 24 个。
3. **成立，要加一句限定**。重跑得到 W2 在 T2 下为 .14，T5 下为 .06。IIA 的说法正确：accept 的效用是 0，"Nein"的效用是 content_warrant − cost，两者都不含 *d*。但这个赔率不变对所有理论都成立，它来自 content_warrant 不依赖 *d* 的建模选择。报告称之为"推出"，实际上是构造出来的，可检验性在于 IIA 本身。
4. **削弱**。按代码，T2 确实不读 `neg_active`，X2 的数值（.42→.41、.23→.18、.07→.08；T3 .47→.06）与 `oed_cells.csv` 一致。但有三个问题：(a) Zimmermann (8c) 的例句和判断没能对原文核实；(b) Zimmermann 给的 (a)(b) 是两种可选的解释，把它们合成 max(*d*, activation) 是我们的选择，说它"最忠实"没有依据（§0 还写成"两个析取支的合取"，措辞自相矛盾）；(c) J4ab 根本没有运行，§2 J4 却写"§6 显示它同时拿下纠正语境和 hearer-new *ja*"。
5. **削弱**。CAT 的出处报告自己标了"未核实"，论证的一半没有核实。"所有认识类理论取同一值"也不成立：按 J2（Kratzer），新同事"可能已经知道"（办公室里的传闻），路人不可能，J2 能把两者分开。familiarity 和 *wir*/*ich* 的差别同样没有排除，报告 §11 也承认这一点。另外 Viesel 原文说，*p* 明显 hearer-new 时用 *ja* "rather exceptional"，而且他的释义里保留了"unquestionably"。所以纯关系读法（没有认识条件）本身也是解读。结论应降为"关系维度是候选解释，需要 X3 检验"。
6. **部分驳斥**。
   - T1 = T4：在代码里是同一个分支，所以"构造上相同"是同义反复，T4 并没有实现。
   - T0 = T3 在 19 个原有现象上：成立。
   - T2 vs T5：不成立。没有拆开 access 时两者已经分开：C5 .58 vs .70，K1 .85 vs .41（csv）。原因是两者的函数形式不同，一个是 1−*x*，一个是 1−know(*x*)。
   - T2 vs T6：不只在 R1/R4/W1 上不同，R2（.70/.88）、C5（.58/.35）、W2（.14/1）也不同。"standing 是否带来责任"在 v4 里不是区别：`blame()` 只算 content 的 overclaim，根本没有 standing 项。
7. **削弱**。mentalist 下 K1 为：T0 .11，T1 0，T2 .02，T3 0，T5 .02，T6 0，大体成立。但机制是 v4 特有的：`response_effects` 里"Woher?"对 H 信度的效应与 accept 完全相同。去掉 liability 以后，standing 挑战对 S 没有任何代价，K1 自然消失（同一原因让 mentalist 下 K2 翻转，T2 为 0，报告没有提）。这是模型内部的联动，不是支持 inclusive 的证据；要成为证据，得先在数据里观察到 K1。
8. **削弱**。C5 .83 vs .58、T1 的 R2 = 0、W1 = 0 都核对无误。但"推出比例"是在宽先验下的稳健性，不是对 Exp 1 数据的拟合（没有用 `fit_existing`）。R2 来自 Viesel 的文献判断，本身就是现有证据。所以准确的说法是："Exp 1 数据不能排除 T1，但文献判断 R2 不利于 T1。"
9. **部分驳斥**。`oed.py` 的设计空间只有 *d* × H × access × neg × {反应、产出}。X1、X2 确实来自扫描，而 X3（关系）和 X4（沉默、撤回、责任）在 `oed.py` 里没有对应变量，是纸面论证。说"JS 扫描挑出四个条件"不对。另外 `oed.py` 默认 N = 60，报告写 40 组，无法确认 csv 用的是哪一个。
10. **成立，要加一句限定**。csv 里 T2、H 不信、*d* = .9 的格为 .06/.36/.58，与报告一致。机制：*x* = .15 时 standing 的理由 .765 大于 content 的理由 .70。"同一尺度不是任何理论的主张"这一自评也准确。但这是 40 或 60 组参数的先验平均，没有报告逐组的方向比例，"尖锐"程度未知。
11. **削弱**。四篇文献都存在，书目正确。但：Anderson 2021 只确认了网页 [W]，"没有拒绝"没有核对；A&L 只读了摘要。(b)"嵌套比较"是 RSA 模型比较的常规做法，不算新意。(a)"没有 *ja* 的 RSA 模型"依据的是非系统检索。(c) 最站得住。
12. **削弱**。Bary 的摘要已核实（double duty、两套、Kaplanian context）。但 v4 没有"共同信念集"：D1/D4 是个人信度和 S 对 H 的信念，也没有 Kaplanian context。说 v4 是"Bary 两套结构的概率实现"言过其实。可以说的是"与 Bary 的区分相容"。E2 体现的是警惕，不直接等于承诺和信念脱钩。

## 引文核查

- Crossref 命中且书目正确：Bary 2025、Yates et al. 2026、Levinson 2026 及其 rejoinder、Krifka 2026、Rubio-Fernandez 2026、Scontras & Tonhauser 2026、Seemann & Scheffler 2025、Döring & Repp 2019、Rieser 2017、Schneider 2022、K&K 2012、Krifka 2015、Warstadt 2022、Lindner 1991（起始页 163）、Jacobs 1991、Zimmermann 2011、Hawkins et al. 2023、Zeevat 2004、Karagjosova 2003、Repp 2013。Döring 2016 的 DOI 可以解析到 HU edoc（不在 Crossref）。没有发现捏造的文献。
- Viesel 2015 原文核对：(1a) Gutzmann 条件、(2) 狗例与"(ja und)?"、(3)、(8) 的定义，引文都准确。
- 小错：
  - Viesel 是 Yvonne Viesel，报告写"他明确说"。
  - Viesel 转引 K&M 的原话是"takes p to be an established fact"（K&M: 6），报告写"firmly established"（经 Döring，p. 15），两处措辞和页码不同，要核对 Döring。
  - K&K 的标题在 Crossref 里拼作"perfomativity"（原文拼写错误），不影响引用。
- 没能核实：Zimmermann (5)(6)(8a–c) 的原文表述、Döring (42)(43)(54)(55) 和 §4.1.2 的引文、Lindner p. 173。报告标的是 [O]，本次无法复查。

## 修正清单

1. §0.1、§1：把"八种分析只差 *w*<sub>T</sub>"改为"T0–T5 只差 *w*<sub>T</sub>；J6/J7/J8 还要动 CG 规则、对象集或反应集"。
2. §0.2、§7：现象数统一为 19+5 = 24（E1a/E1b 未跑）。
3. §2 J4：删去"§6 显示 J4ab 同时拿下……"，或者真正跑一个 J4ab 列；"最忠实""析取支的合取"改为"我们的组合读法"。
4. §0.3、§7：T2 vs T5 在 C5、K1 上已经不同；T2 vs T6 还差在 R2、C5、W2。删去"T2：standing 进入 blame"（v4 的 `blame()` 没有 standing 项），或者先实现这一项。
5. §6.1 的 mentalist 一条：注明 K1 消失源于"Woher?"与 accept 的信度效应相同、mentalist 下 standing 挑战对 S 无代价；补上 K2 在 mentalist 下翻转；删去"对 inclusive 主张有利"。
6. §6.1 的 C5：注明这是先验稳健性比例，不是拟合；补上"R2 是不利于 T1 的文献证据"。
7. §0.4、§8：注明只有 X1、X2 来自 JS 扫描，X3、X4 是纸面论证；核对 N = 40 还是 60。
8. §0.2、§6.2、X3：CAT 与 BN 的论证降级为"待 X3 检验"；补上 J2 和 familiarity 两种可能的认识类分离；引入 Viesel 的"rather exceptional"。
9. §3、§9：把"Bary 两套结构的概率实现"改为"与 Bary 的区分相容"；v4 没有共同信念集，也没有 Kaplanian context。
10. §9：(b) 嵌套比较不列为新意；Anderson 2021"没有拒绝"要读原文确认。
11. 小处：Viesel 用"她"；K&M 的引文措辞和页码对照 Viesel (p. 6) 核实。
