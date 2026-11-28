# 路线 B：能容纳各家理论的原型（theory-accommodating prototype）

状态：独立研究报告，2026-11-27。对应 `proposal_draft.md` §2。没有参考其他层的报告。
可复现代码：`writing/proposal-poster/research/B_theory_code/`（`theory_space.py` 用 monkeypatch 把各理论接到 `commitment_v4.py` 上，`oed.py` 做设计扫描；结果在 `theory_table.csv`、`oed_cells.csv`）。运行环境：`~/miniconda3/envs/RSArg/bin/python`（base 环境的 scipy 与 numpy 不兼容）。

标记：**[待定]** 需要一起拍板；**[弱点]** 最容易被问倒；**[未核实]** 没能在数据库或原文里确认；**[解读]** 把别人的理论写成参数时我们做的选择。

---

## 0 结论摘要

1. **模型族可以写成一个函数加三个开关。** v4 里 *ja* 的 standing 条件只出现在一个量上：`standing_warrant(params, ctx, JA)`，即 H 凭自己的证据有多大理由挑战 standing。文献里的八种 *ja* 分析（J1–J8），在我们的读法下都是这个 warrant 函数 *w*<sub>T</sub>(*x*<sub>H</sub>, *d*, access, activation, relation) 的不同取法。CG 架构和听话人推理深度分别对应 `accountability`、新的 `hearer_source`/`silence_commits` 开关，以及 `infer_speaker`/depth。所有下游行为（产出、反应、社会意义、责任）都由同一套 liability + RSA 机制推出。
2. **按 21+5 个可计算现象跑了 100 组随机参数**（§6.1）。v4 的现状（T2，Lindner/Zimmermann/Jacobs 式"无争议"）在计算出的现象上最好；但有三个结果需要改写 proposal：
   - 草稿的关键预测"'Nein' 只随 H 的反对程度变化"**推不出来**（W2：T2 下 14%）。原因是反应用 softmax，"Woher?"上升时会挤掉"Nein"的份额。可以推出、也可以检验的说法是 **"Nein":接受 的赔率不随可争议度变化**（Luce 选择公理的推论）。
   - **纠正语境**（K1）在 T2 下只在 *p* 可争议时成立。对不可争议、可感知的 *p*（Zimmermann 2011 的 *#Nein, das ist ja ein Hase*），T2 预测 *ja* 照样可用，与文献判断相反。拿下这一格需要 Lindner 原定义里的"被激活的矛盾命题"（T3）。也就是说，Zimmermann 的完整表述其实是 T2 ∧ T3 两个析取支的合取，而 v4 只实现了一半。
   - **新同事的两只猫**（*Wir haben ja zwei Katzen*，可以）和**街上对路人**（*#Ich habe ja eine Tochter*，Zimmermann 2011 (8a)；Döring 2016 (42)）在所有认识类理论里落在同一格：*p* 不可争议、H 无从得知、S 是权威。没有任何认识类 warrant 能把它们分开，只有 Viesel (2015) 的关系论元（*p* 解释另一个 *q*，而不是回答 QUD）能分开。所以草稿 A6 的"冗余之谜 / 关系论元"不能放在可选扩展里，它是数据要求的第四个维度。**[待定]**
3. **当前现象上无法区分的理论对**：T1 与 T4（CG 预设 vs Krifka 式承诺提议）完全相同；T0 与 T3 在原有 21 个现象上相同；T2 与 T5（K&K 2012 的"正常情况下可查明"）只在 access 与 disputability 被拆开操纵时分开；T2 与 T6（Gutzmann 式 use-conditional）只在"Woher?"是否可用、以及 standing 是否带来责任上分开。§7 给出每一对的分离测量。
4. **最有区分力的 4 个实验条件**（§8，按 prior-predictive Jensen–Shannon 散度排序）：
   - X1：H 的认识状态 × 可争议度 × 证据可得性，测三种反应；
   - X2：可感知、不可争议的 *p* 上的纠正，测产出；
   - X3：同一个 hearer-new 的 *p*，分别作解释、作回答、孤立出现，测可接受度和"Ja, und?"；
   - X4：接受之后的测量，包括沉默是否算 H 的承诺、事后撤回的代价、standing 失实时的责任。
5. **新意**（§9）：A&L 2013、Krifka 2015、Bary 2025 各自给了一种 CG 架构，都没有概率听话人，也没有由证据驱动的反应选择。Anderson 2021 给了概率化的多轮 CG，但没有承诺、没有拒绝。我们的新东西有三件：(a) 把非真值条件意义写成"挑战理由函数"，使 use condition 产生定量的反应和产出预测；(b) 同一个嵌套族里做理论比较；(c) 三种拒绝（"Nein" / "Woher?" / "Ja, und?"）作为识别"挑战了哪个对象"的测量。

---

## 1 统一模型族

v4 的五个定义（见 `commitment_v4.py` 文档串）可以压成下面的骨架。T 表示一个理论配置，只有带下标 T 的量随理论变化。

- 话语 *u* 让 S 对 H 承诺一组对象 Obj<sub>T</sub>(*u*)（`OBJECTS` / `objects()`）。
- 每个对象 *o* 有一个**挑战理由**（warrant）*w*<sub>T,o</sub>(*x*<sub>H</sub>, ctx) ∈ [0,1]，它表示 H 凭自己的证据有多大理由挑战 *o*。content 的理由在所有理论里相同：`content_warrant() = max(1 − 2x_H, 0)`。
- S 的 liability（`liability()`）：*L*(*u* | *x*<sub>S</sub>, *o*<sub>S</sub>) = λ · Σ<sub>o∈Obj(u)</sub> E<sub>x<sub>H</sub>∼B<sub>S</sub>(·|x<sub>S</sub>,o<sub>S</sub>)</sub>[ *w*<sub>T,o</sub>(*x*<sub>H</sub>) · overclaim<sub>o</sub> ]。
- H 的反应（`response_policy_all()`）：P(*r* | *u*, *x*<sub>H</sub>) ∝ exp(α<sub>r</sub> · (*w*<sub>T,o(r)</sub>(*x*<sub>H</sub>) − cost<sub>r</sub>))，其中 *r* ∈ {accept, Nein, Woher}；在 T7 下还要加上"Ja, und?"。
- S（`speaker()`）按目标 *g* 在说服和准确之间加权，减去 liability 和形式代价，再做 softmax；H（`listener_posterior()`）反推 (*x*<sub>S</sub>, *g*, *o*<sub>S</sub>)。
- CG 更新（`common_ground()`、`response_effects()`）：被接受的对象进入 CG，被挑战的对象离开；接受让 H 承诺 content，对所有 marker 一样（这是 Geurts 2019 的 Acceptance principle）。

**三个维度对应的代码位置：**

| 维度 | 变什么 | 代码里的量 |
|---|---|---|
| 1 *ja* 的 standing 条件 | *w*<sub>T,ja</sub> 的形式及其输入（*d*、access、activation、relation） | `standing_warrant(params, ctx, JA)`；T6 还改 `response_policy_all` |
| 2 CG 架构 | 有没有 accountability；接受或沉默是否让 H 成为 source；对象集合里有没有话语关系 | `Params.accountability`、新开关 `hearer_source`、`silence_commits`、`OBJECTS` |
| 3 听话人推理 | 字面接受 / 反推 S / 更深；H 是否推断 S 所假定的 CG | `Params.infer_speaker`；`listener_posterior` 对 *o*<sub>S</sub> 的边缘化；depth 开关（未实现） |

这个骨架的要点是：**理论之间的分歧被压到 *w*<sub>T</sub> 上，其余机制不动。** 这符合 parsimony 原则：没有为某个 marker 加专门机制，每个理论只贡献一条词汇条目，即 standing 对象和它的挑战理由。

---

## 2 维度 1：*ja* 的 standing 条件

每个理论分四栏：来源和原始表述（尽量用原文；只读到综述的会注明）、精确读法、在 v4 里的开关、需要做的解读。代码里的编号是 `theory_space.py` 的 `THEORY["ja"]`。

### J0 无 standing（基线）

- 读法：*ja p* = *p* 加上形式代价。
- 开关：`T0`，*w* ≡ 0。
- 用途：检验"纯推理、不靠词汇条件"能走多远。Scontras & Tonhauser (2025) 对 *know* 的投射和 Warstadt (2022) 对预设触发都走这条路。§6 的结果显示，在 v4 里 J0 推不出 R1、R4、E3、P2、P3，所以 *ja* 至少需要一个可被挑战的对象。

### J1 强 CG 预设：*p* 已在 CG 中

- 来源：
  - Döring (2016: 52, 例 (55))："c + [ja φ] defined if φ ∈ CG(c) & φ ∉ SAL(c)"，即 *p* 已在 CG 中但不显著。她同时要求 *ja* 句在话语上支持另一个单元（例 (54)）。
  - Kratzer & Matthewson (2009: 15，经 Döring 2016 转引)：S 认为 *p* "firmly established"，因此不把 *p* 是否成立当作需要探究的问题。
  - Zeevat (2004)："*ja* presents [p] as common ground"（经 Viesel 2015 转引）。
- 读法：standing 对象是"H 已经知道 *p*"。H 越不知道，挑战理由越强，与 *p* 有没有争议无关：*w* = 1 − know(*x*<sub>H</sub>)，know(*x*) = max(2*x* − 1, 0)。
- 开关：`T1`。
- **[解读]** v4 没有"知道"与"信度"的区分，我们用信度超出 .5 的部分代表"已知"。K&M 的"firmly established"更接近 S 的态度而不是 H 的状态；把它放进 J1 是 Döring 和 Grosz 的读法。

### J2 Kratzer (1999)：H 可能已经知道

- 来源：经 Zimmermann (2011: 例 (6)) 转引，⟦ja⟧ = λp.λs.(p(w<sub>s</sub>) & might(s)(λs′.know(s′)(p)(addressee)))，即就 S 所知，H 可能已经知道 *p*。原文是 Cornell Context-Dependency Conference 的会议稿。**[未核实：原文]**
- 读法：这是 S 一方的条件。只有 S **知道** H 不可能知道时，条件才被违反。
- 开关（未运行）：*w* = (1 − know(*x*<sub>H</sub>)) · P<sub>S</sub>(H 不知道 | *o*<sub>S</sub>)。liability 里本来就对 S 关于 H 的信念 B<sub>S</sub> 取期望，所以 J2 是 J1 加上"只看 S 的信号"。
- 预测：对完全陌生、S 不知道 H 知道什么的听话人，*ja* 可用；对 S 明知 H 不可能知道的事（自己的女儿），*ja* 不行。这一点把它和 J1、J3 分开（见 BN 行）。**[解读]** S 是否"知道"H 不知道，取决于关于"谁可能知道什么"的世界知识，例如家事对路人不可知。这正是 §4 LLM 层要提供的量。

### J3 Jacobs (1991)：H 不怀疑 *p*

- 来源：经 Döring (2016: 9) 转引，J-ASSERT 表达 S 相信 ¬B-Cons(ad, ¬φ)：H "neither believes that this proposition is false nor considers the possibility of its being false"（Jacobs 1991: 146）。
- 读法：只要 H 心里有怀疑，就有挑战理由；H 的怀疑程度用 1 − *x*<sub>H</sub> 表示。
- 开关：与 v4 的 `T2` 同形，但不乘 *d*。**[解读]** v4 乘了 *d*（"可争议度"），这是 Grosz 对 Jacobs、K&M 的读法："两只猫的例子里 S 是权威，所以 H 不会怀疑"。也就是说，*d* 把"H 有没有理由怀疑"这个世界知识量引进来了。Jacobs 原文是否允许这一步要核对。

### J4 Lindner (1991) / Zimmermann (2011)：无争议（uncontroversial）

- 来源：Zimmermann (2011: 例 (5))：⟦ja⟧(p) = p is true and speaker believes p uncontroversial。他给出的两种解释：
  - (a) *p* 被 H 共享，或 H 掌握足够证据判断 *p* 为真；
  - (b) 按 Lindner (1991: 173)，话语当下没有被激活的、与 *p* 矛盾的命题 *q*。
- 读法 J4a（证据型，**v4 现状**）：*w* = *d* · (1 − *x*<sub>H</sub>)，开关 `T2`。
- 读法 J4b（激活型）：*w* = activation(¬*p*) · (1 − *x*<sub>H</sub>)，开关 `T3`；`ActiveContext.neg_active` 是可观察的话语状态，不是潜变量。
- 合取读法 J4ab：*w* = max(*d*, activation) · (1 − *x*<sub>H</sub>)。这是对 Zimmermann 完整表述最忠实的写法。**[待定]** 是否把 v4 改成这个版本。§6 显示它同时拿下纠正语境和 hearer-new *ja*。
- 关于草稿：草稿把"¬*p* 没被摆上桌面"记在 Jacobs / K&M 名下。按 Zimmermann 的综述，这其实是 Lindner 本人对"无争议"的定义。引用需要改。

### J5 Kaufmann & Kaufmann (2012)：正常情况下可查明

- 来源（原文 SALT 22，例 (9)、(28)）：
  - (9a) uncontroversiality："normally in a situation like c, any rational agent whose goal is to find out whether p, does find out whether p (from information already available or in the immediate surroundings)"；
  - (9b-i) *ja*：c 是正常的。*doch* 则是 c 不正常。
  - (28)–(29) 用 circumstantial modal base 加 normalcy ordering source 写成 S 的承诺。
- 读法：standing 关乎**证据可得性**，与 *p* 有多少人争论是两回事。*w* = (1 − access) · (1 − know(*x*<sub>H</sub>))。
- 开关：`T5`，`ActiveContext.access`；缺省为 1 − *d*，此时 T5 与 T2 几乎重合。
- 优点：在这个读法下，"H 刚问过"本身说明 H 没能查明，所以回答里的 *#ja*（Zimmermann (8b)；Döring (43)）自然被排除；H 看错了（兔子当成野兔）说明情境不正常，应该用 *doch*。
- **[解读]** 两只猫的例子里，S 的话本身算不算"已有信息"？如果算，T5 预测可用；如果不算，T5 预测不可用。K&K 没讨论这一点。

### J6 Döring (2016 §4.1.2) 的 Krifka 式读法：提议 H 本来就有的承诺

- 来源：Döring (2016: 50–51) 引 Krifka (2015: 342) 对 question tag 的分析："S1 can propose S2 φ because φ is understood as a commitment that S2 has already anyway … If S2 does not react, then the proposed commitment obtain[s]"。她说这个想法"can also be transferred to ja"，但只作为旁注，主分析仍是 J1。同类的还有 Rieser (2017)：*ja* 预设 H 的 public belief（**[未核实：只读到摘要]**）。
- 读法：standing 条件与 J1 相同（H 本来就承诺 *p*），但对象记在**承诺空间**里。由此有两条 CG 后果：
  - H 不反应，就被记为承诺了 *p*（沉默即承诺）；
  - H 的承诺是 source commitment 而不是 dependent commitment（Gunlogson 2008 的区分），事后撤回的代价更大。
- 开关：`T4` = `T1` 的 warrant，加上 CG 开关 `silence_commits=True`、`hearer_source=True`（未实现；v4 里 `response_effects` 和 `common_ground` 对所有 marker 一视同仁）。
- 在现有现象上 T4 与 T1 完全相同，只能用接受之后的测量区分（§7、X4）。

### J7 Viesel (2015)：关系论元

- 来源（原文，Amsterdam Colloquium 20，pp. 418–427，例 (8)）："⟦ja⟧(p)(q) iff p is true, p is not used to answer to the QuD, and p explains q"。他明确说，"*p* 是共享知识"对 *ja* 的适切既不充分（例 (2)：新邻居牵着显然是自己的狗说 *Das ist ja mein Hund*，听者只能回 "… (ja und)?"）也不必要（例 (3)）。Döring 的 (54) 和 Döring & Repp (2019)、Seemann & Scheffler (2025) 的语料与实验都支持 *ja* 与因果、论证类话语关系相关。
- 读法：*ja* 多承诺一个关系对象 rel = Explain(*q*, *p*)，并且承诺 *p* 不回答当前 QUD。它的挑战理由：
  - *w*<sub>rel</sub> = 1，当 ctx.relation ∈ {answer, none}；
  - *w*<sub>rel</sub> ≈ 0，当 ctx.relation = explain。
  对应的拒绝是"Ja, und?"。
- 开关（未实现）：在 `OBJECTS[JA]` 里加 `"relation"`，在 `RESPONSES` 里加 `challenge_relation`，在 `Context` 里加 `relation` 字段。v4 文档串里写过 "the support relation (object c) is … constant across markers, so it is left out"。J7 的主张恰恰是：这个对象**不**在各 marker 间恒定。
- 与 CG 架构的接口：Asher & Lascarides (2013) 的 SDRT 框架本来就让说话人对话语关系作承诺，J7 最自然的宿主就是那里。**[解读]** 至于 J7 的关系对象是否也带 H 的认识条件（Viesel 的 (1) 保留了 Gutzmann 的条件作比较），我们取"只有关系、没有认识条件"的纯读法，再与 J4 的合取作为另一个配置。

### J8 Gutzmann：use-conditional / 表达义

- 来源：
  - Gutzmann (2009, *Sprache und Datenverarbeitung* 33)，经 Viesel (2015) 例 (1a) 转引：*ja*(p) 的 use condition 为 ✓，当且仅当 S 相信 *p* 是 S 与 H 的共同知识，或者 *p* 当场可验证。**[部分核实：只确认了书目，经两篇引文]**
  - Gutzmann (2015) 是 use-conditional 语义的总体框架。
- 读法：standing 是**不进入承诺**的使用条件。违反它会让话语不适切（S 承担一个形式上的代价），但它不是 H 能用"Nein"或"Woher?"挑战的对象（Potts 2005 的 expressive 不可否认性），也不产生责任。
- 开关：
  - `T6`：warrant 形式同 T2，但关掉 H 的 standing 挑战（在 `response_policy_all` 里置 0），保留 S 一方的代价；
  - `T6b`（未运行）：允许 metalinguistic 的"Woher?"（von Fintel 2004 的 "Hey, wait a minute" 检验），但挑战不改变 CG、standing 不计入 `blame`。
- **[解读]** Döring 自己说 *ja* "operate[s] on the expressive level, answering with 'No' would only reject the truth-conditional content"，同时又说"Woher?"可以。可见在她那里，表达义可以被元层面的反应挑战。所以严格的 T6 并非 Gutzmann 的立场，而是一个极端点；T6b 更接近原意。

### 本报告没有单列的分析

- Karagjosova (2003, 2004)：*ja* 标记 *p* 为 CG，属于 J1 类。
- Repp (2013)：CG management 算子，属于 J1、J6 之间。
- Schneider (2022)：*ja* 修饰言语行为，直接更新 CG，属于 J6 类。
- Egg & Zimmermann (2012)：重音 *doch*，主要关乎 *doch*。
- McCready & Zimmermann (2011) 的"epistemic particles"：经 K&K 转引。

---

## 3 维度 2：CG 架构

| 配置 | 来源 | 读法 | 在 v4 里 |
|---|---|---|---|
| C-box | Stalnaker (2002)；Geurts SEP §2 | CG = 命题集；断言是提议，不被拒绝就加入；没有个人承诺，也没有分级的高阶信念 | 理想化为 S 确切知道 H 的状态（旧 `commitment_model.Theory.shared_cg`）+ `accountability=False` + standing 并入 content |
| C-ment | Clark & Marshall (1981)；Geurts SEP §3.4 的 bounded mutual belief | 有限深度的高阶信念，没有 accountability | `accountability=False`（v4 的 mentalist lesion） |
| C-norm-ind | Gunlogson (2004, 2008)；Farkas & Bruce (2010)；Krifka (2015)；Geurts (2019)；Lauer (2013) | 个人承诺集 + 接受规则。F&B 有 table 和 projected set；Krifka 有 commitment space 和 meta-speech act / denegation；Gunlogson 分 source 和 dependent；Geurts 有 Acceptance principle | `accountability=True`；接受时 H 是否作为 source（`hearer_source`）；沉默是否算接受（`silence_commits`）；不反推说话人时即 `infer_speaker=False` |
| C-two-set | Bary (2025) | 共同信念集与承诺集严格分开，外加 Kaplanian context，用来记录言语行为对世界的改变；她批评 F&B 让 CG "do double duty" | v4 inclusive 已经是两套：信念层是 D1/D4，承诺层是 D2/D5 |
| C-SDRT | Asher & Lascarides (2013) | 对话语关系的公开承诺 + 偏好（策略性对话）+ implicature 的 safety | 需要 J7 的关系对象；可以借用它的 relation 承诺 |
| C-incl | Geurts SEP §5 | 两者互补；"mutual commitment implies mutual belief by default"（他说这个结论是暂定的） | v4 inclusive，但默认联系是**推出来的**，不是规定的 |

**一个值得写进论文的区分。** Geurts SEP §5 的 inclusive 观把"承诺默认蕴涵信念"当作一条联系原则；Bary (2025) 则强调两套之间可以脱钩（承诺了不信的，共信了没承诺的）。v4 里联系既不规定也不切断，而是由 H 反推一个有 liability 的说话人得出：说话人有动机时，承诺就不再蕴涵信念（E2：interested speaker persuades less）。所以 v4 可以说是 **Bary 式的两套结构，在其上推出 Geurts 式的默认联系及其失效条件**。这比"我们是 inclusive"更精确。

**[解读]** v4 的 box lesion 同时关掉三件事（accountability、inference、standing）。按 Geurts 的定义，box 只排除承诺和高阶信念，并不排除听话人推理。Qing, Goodman & Lassiter (2016) 就是"Stalnaker 式 context set + RSA 推理"。所以"box + 推理"应当作为一个单独的配置，现在的 box lesion 把维度 2 和维度 3 混在了一起。**[待定]**

---

## 4 维度 3：听话人推理与概率 CG 推理

| 配置 | 来源 | 在 v4 里 |
|---|---|---|
| L0 按字面接受 | F&B、Krifka 的纯规则读法 | `infer_speaker=False` |
| L1 反推说话人的 (*x*<sub>S</sub>, *g*, *o*<sub>S</sub>) | Franke & Jäger (2016)；Degen (2023) 的综述 | v4 缺省 |
| L1 + 推断 S 所假定的 CG | Qing, Goodman & Lassiter (2016)：听话人联合推断世界和说话人假定的 context set | v4 已经对 S 关于 H 的信号 *o*<sub>S</sub> 求后验，这就是 QGL 的结构，只是对象从命题集换成了 H 的信度 |
| 多轮 CG 更新 | Anderson (2021, SCiL)：多轮 RSA 的 conversation update system | `public_record.py` 的 `LEARNING_RATE`（已注明出处） |
| 先验调节投射 / 无词汇 CG 约束 | Degen & Tonhauser (2021)；Scontras & Tonhauser (2025, SuB 29；2026, *Meaning*) | 对应 J0 加强推理；§6 显示在 v4 里不够 |
| 预设触发 = 话语效用 | Warstadt (2022) | 同上；可作为 J0 的强版本 |
| 警惕（vigilance） | Fang, Hawkins, Wu & Franke (2025, CogSci)：听话人考虑说话人可能有偏，从选择性真话中学习 | 目标先验 `goal_mean`、`goal_concentration`；E2 |
| 伙伴 vs 群体 | Hawkins et al. (2023)：从伙伴到群体的分层推断 | self-sampling（D1）对应群体层，`familiarity` 对应伙伴层（P2/P3） |
| L2 / 更深 | Franke & Jäger (2014) 的 back-and-forth | 未实现。**[待定]** 是否值得：v4 里 S 已预判 H 的反应，有效深度约为 S2 |

**维度 3 对维度 1 的意义。** J0 能否成立，取决于维度 3 有多强。Scontras & Tonhauser 和 Warstadt 的路线认为，词汇里不必写 CG 条件，投射可以由推理推出。在 v4 里这条路走不通，原因很具体：J0 下 *ja* = bare + 代价，没有可供推理的意义差别，所以"Woher?"、R4、E3 都不会出现（§6.1）。这不否定 Scontras & Tonhauser，而是说明：**要么给 *ja* 一个对象，要么给它一个 QUD 层面的差别（J7）**。纯靠代价差别不够。

---

## 5 现象清单（固定）

**可计算，来自 `phenomena_v4.py`：** R1–R4、P1–P5、C1–C5、A1–A3、E2、E3。E1a/E1b 与 *ja* 的理论无关，而且很慢，没有跑。

**可计算，新增在 `theory_space.EXTRA`：**

| id | 现象 | margin 的定义 |
|---|---|---|
| W1 | "Woher?" 随可争议度上升 | P(Woher \| new, *d*=.8) − P(Woher \| new, *d*=.2) |
| W2 | "Nein" 不随可争议度变化 | .02 − \|ΔP(Nein)\| |
| K1 | 纠正语境：熟悉的 S 知道 H 怀疑（且 ¬*p* 已被 H 说出）时 *ja* 下降 | P(ja \| ja∨bare) 在信号 new 与信号 low+activation 之间的差 |
| K2 | hearer-new 的 *ja*：*p* 不可争议时更容易说 | P(ja \| ja∨bare, *d*=.05) − P(…, *d*=.8) |
| K3 | 固定 *d* 时，证据可得性降低"Woher?" | access .1 与 .9 的差 |

**只能纸面推演（需要新机制或新变量）：**

| id | 现象 | 来源 |
|---|---|---|
| Q | 回答里的 *#ja*：*Wer hat gewonnen? — #Peter hat ja gewonnen* | Zimmermann 2011 (8b)；Döring 2016 (43) |
| BN | 对路人报新闻：*#Ich habe ja eine Tochter* | Zimmermann 2011 (8a)；Döring 2016 (42) |
| CAT | 新同事，解释性：*Wir haben ja zwei Katzen* 可以 | Grosz 综述，经项目笔记转引。**[未核实：原例语境]** |
| HASE | 不可争议、可感知的 *p* 上的纠正：*#Nein, das ist ja ein Hase* | Zimmermann 2011 (8c) |
| UND | 没有关系时的"Ja, und?" | Viesel 2015 (2) |
| DEN | *ja* 与 *bekanntlich* 的可否认性 | 我们的预测；R4 是它的可计算部分 |
| SOC | 社会意义 | E3（可计算）+ 操纵性用法（Döring 2016 第 10 章） |
| RET | 接受后撤回的代价 | 新 |
| SIL | 沉默是否算 H 的承诺 | Krifka 2015: 342 |

---

## 6 结果

### 6.1 计算出的 理论 × 现象 表（inclusive CG，100 组随机参数，数值为推出该现象的参数比例）

参数先验用 `phenomena_v4.sample_params`，种子为 7；完整矩阵（含 mentalist 和 no_infer 两种 CG 配置）见 `theory_table.csv`。粗体是与 T2 相差 ≥ .3 的格。

| 现象 | T0 无 | T1 CG 预设 / T4 | T2 无争议（v4） | T3 ¬*p* 激活 | T5 K&K | T6 UC（严格） |
|---|---|---|---|---|---|---|
| R1 Woher 而非 Nein | **0** | 1 | 1 | **0** | 1 | **0** |
| R2 不可争议的新 *p* 被接受 | .74 | **0** | .70 | .74 | .70 | .88 |
| R3 只有不信者说 Nein | 1 | 1 | 1 | 1 | 1 | 1 |
| R4 *ja* 比 *bek* 易挑战 | **0** | 1 | 1 | **0** | 1 | **0** |
| P1 false consensus | .94 | .75 | .97 | .94 | .93 | .96 |
| P2 群体 CG | **.03** | .93 | .87 | **.03** | .89 | .95 |
| P3 个人 CG | **0** | .97 | .86 | **0** | .91 | .88 |
| P4 争议下多用 hedge | 1 | .98 | 1 | 1 | 1 | 1 |
| P5 强目标避免 hedge | 1 | 1 | 1 | 1 | 1 | 1 |
| C1 承诺传递信心 | .68 | .65 | .66 | .68 | .65 | .66 |
| C2 *ja*、*bek* 显示更强目标 | 1 | .98 | 1 | 1 | 1 | 1 |
| C3 共识诉求说服中立者 | 1 | 1 | 1 | 1 | 1 | 1 |
| C4 分歧群体中较弱 | .76 | .76 | .76 | .76 | .76 | .76 |
| C5 *bek* 说服力低于 *ja*（Exp 1） | **.13** | .83 | .58 | **.13** | .70 | .35 |
| A1 hedge 降低责备 | 1 | 1 | 1 | 1 | 1 | 1 |
| A2 所有承诺都欠更正 | 1 | 1 | 1 | 1 | 1 | 1 |
| A3 "Woher?" 保留 *p* | 1 | 1 | 1 | 1 | 1 | 1 |
| E2 有利益的说话人说服力低 | 1 | 1 | 1 | 1 | 1 | 1 |
| E3 *ja* 显示"S 认为我同意" | **0** | .98 | .98 | **0** | .98 | 1 |
| W1 Woher 随 *d* 上升 | **0** | **0** | 1 | **0** | 1 | **0** |
| W2 Nein 不随 *d* 变化 | **1** | **1** | .14 | **1** | .06 | **1** |
| K1 纠正语境 *ja* 下降 | **.11** | **.10** | .85 | .95 | **.41** | .99 |
| K2 hearer-new *ja* 不可争议时更易 | **.36** | **.30** | 1 | **.36** | 1 | 1 |
| K3 可得性降低 Woher | 0 | 0 | 0 | 0 | **1** | 0 |

**读表：**

- 由 CG 架构的规则决定、在维度 1 上没有区分力的现象：R3、P4、P5、C1–C4、A1–A3、E2。它们不能作为维度 1 的证据。A3 在 T0 下也成立，因为 `common_ground()` 读的是 `OBJECTS`，与 warrant 无关。论文里应说明 A3 是 D5 的规则，不是推导。
- **R2 vs W1 是 T1 与 T2 的分界：** T1 下 *d* 不起作用，所以 hearer-new 的不可争议 *p* 也会被问"Woher?"。T2 的 R2 只有 .70：在一部分参数下，即便 *d* = .05，"Nein"和"Woher?"加起来也超过一半。
- **W2 在 T2 下不成立**（.14），这是对草稿 §5"关键预测"的修正。T2 下 *d* 升高时"Woher?"变多，"Nein"的份额按 softmax 被挤掉。可以推出的是赔率不变：P(Nein)/P(accept) = exp(α(*w*<sub>content</sub> − cost))，不含 *d*。这是 Luce 选择的性质（IIA）。所以要检验的是"Nein:接受"的赔率，而不是"Nein"率本身。**[弱点]** 人类反应未必满足 IIA；如果"Woher?"和"Nein"在受试眼里是相近的选项（都属于"不接受"），nested logit 更合适。
- **K1 纠正语境**：T3、T6 最强，T2 为 .85。但 .85 只是方向成立的比例：按 `oed_cells.csv`，T2 下 P(ja | ja∨bare) 的下降最多约 .05，而 T3 从 .47 降到 .06。另外 K1 是在 *d* 的随机先验下测的，§6.2 显示 T2 在 *d* 很低时失效。（T6 的 .99 来自 S 一方的不适切代价，与 T2 同形。）
- **C5**（Exp 1 的数据效应）在 T1 下最好（.83），T2 只有 .58。在现有数据上，T1 和 T2 各有一项优势：T1 在 C5，T2 在 R2。现有数据**不能**排除 T1。
- **mentalist CG**（`accountability=False`）下，K1 在所有理论里都≈0（见 csv）：纠正语境的效应要求 accountability。这一条把维度 2 和维度 1 连起来了，对 inclusive 主张有利。

### 6.2 纸面推演：需要 v4 没有的变量的现象

✓ = 预测与文献判断一致，✗ = 不一致，~ = 取决于 [解读]。

| 现象 | J0 | J1/J6 CG 预设 | J2 Kratzer | J3 Jacobs | J4a 无争议（v4，T2） | J4b 激活（T3） | J4ab 合取 | J5 K&K | J7 Viesel | J8 UC |
|---|---|---|---|---|---|---|---|---|---|---|
| Q 回答中 *#ja* | ✗ | ✓ | ~（S 知道 H 不知道，因为 H 刚问过）✓ | ✗ | ✗ | ✓（问题激活了对立选项） | ✓ | ✓（H 没能查明） | ✓（回答 QUD） | 随 J4a |
| BN 对路人 *#Tochter* | ✗ | ✓ | ✓ | ✗（S 是权威） | ✗ | ✗ | ✗ | ✓ | ✓（没有 *q*） | ✗ |
| CAT 新同事 *Katzen* 可以 | ✓ | ✗ | ✗ | ✓ | ✓ | ✓ | ✓ | ~（S 的话算不算可得证据） | ✓（解释 *q*） | ✓ |
| HASE 可感知 *p* 的纠正 *#ja* | ✗ | ✓ | ✓ | ✓ | **✗**（*d* 低） | ✓ | ✓ | ✓（不正常 → *doch*） | ✓（回答 QUD） | ✗ |
| UND "Ja, und?" 作为拒绝 | — | — | — | — | — | — | — | — | **✓ 唯一** | — |
| R1 Woher / #Nein | ✗ | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ | ✓ | ~（"Woher?"不针对关系） | ~（T6 ✗，T6b ✓） |
| SOC E3 | ✗ | ✓ | ~ | ✓ | ✓ | ✗ | ✓ | ✓ | ? | ✓（T6） |

**这张表的结论：**

1. 只有 **J7 和 J5 同时拿下 Q 和 BN**。J5 的代价是 CAT（要看 [解读]），J7 的代价是 R1 和 E3（它没有认识对象）。
2. **CAT 与 BN 在所有认识类 warrant 下取值相同**：*d* 低、可得性低、H 是新的、S 是权威。它们的差别在话语角色：CAT 在解释某个 *q*，BN 是孤立的新闻。所以模型族必须有关系维度，而**最小的可行配置是 J4ab ∧ J7**：*ja* 承诺两个 standing 对象，一个认识对象（被"Woher?"挑战），一个关系对象（被"Ja, und?"挑战）。这仍然是"一个词汇条目 + 一般推理"，没有为某个现象单独加机制。
3. HASE 是 v4 现状（J4a）的直接反例。修正办法是 J4ab：*d* 不只是条目的固定属性，H 的公开否认会把 *p* 在本次对话中"激活为有争议"。这与 Lindner 的原意一致，不需要新机制，只需在 `Context` 里加一个可观察的字段。

---

## 7 不可区分的理论对与分离测量

| 理论对 | 在哪些现象上相同 | 分离它们的测量 | 预测方向 |
|---|---|---|---|
| J1 vs J6（T1 vs T4） | 全部 26 个可计算现象（构造上相同） | (a) **沉默是否算 H 的承诺**：H 对 *ja p* 不反应，第三方随后问"H 同意过 *p* 吗？"；(b) **接受后撤回的代价**：H 先接受，后来说 *Das stimmt doch gar nicht*，评"H 有多前后不一" | J6：*ja* > bare（H 作为 source 被提议了承诺）；J1 和 v4 D5：*ja* = bare |
| J0 vs J4b（T0 vs T3） | 原有 21 个现象 | K1、HASE、Q：激活对立命题之后的 *ja* 产出 | J4b 下降，J0 不变 |
| J4a vs J5（T2 vs T5） | 原有 21 个现象（access 缺省为 1 − *d*） | **证据可得性与可争议度分开操纵**：可感知但有争议（*Da drüben steht ja ein Zeppelin* 对着一个怀疑飞艇存在的人？）vs 不可感知但无争议（S 的私事） | T5：可得性降低"Woher?"；T2：只有 *d* 起作用（K3） |
| J4a vs J8（T2 vs T6） | 除 R1、R4、W1 以外 | (a) "Woher?"是否作为可用选项被选择；(b) **standing 的责任**：S 说了 *ja p*，事后发现 H 不可能知道 *p*，S 是"做错了事"（被责备、欠道歉）还是只是"说得怪" | T2：standing 进入 `blame`；T6/T6b：只有适切性下降，没有责备 |
| inclusive vs mentalist（维度 2） | R、C、E2 等 | 欠更正（A2）、责备（A1）、纠正语境（K1） | 旧 `design_analysis.py` 的结果：仅用反应测量、80 名被试时，mentalist 与 inclusive 的模型恢复率为 0.99；只用评分时为 0.51（`results/design_analysis/recovery_ablation.csv`）。**[弱点]** 那是旧模型 `commitment_model.py`，不是 v4 |
| L0 vs L1（维度 3） | R1–R4、A1–A3 | 目标推断（C2）、信心推断（C1）、警惕（E2） | L0 下全部为 0 |
| J4ab vs J7 | Q、HASE | CAT vs BN；"Ja, und?" vs "Woher?" 的选择；E3 | J7 没有"S 认为我同意"的社会意义，除非与 J4 合取 |

---

## 8 最有区分力的实验条件

**方法。** 对每对理论、每个设计格，把参数积分掉，算两种理论 prior-predictive 分布之间的 Jensen–Shannon 散度（`oed.py`，40 组参数）。这是 Myung & Pitt (2009)、Cavagnaro et al. (2010) 模型区分式 OED 的最简单版本；Ouyang et al. (2018) 的 webppl-oed 用的是同一种期望信息增益。设计空间：

- *d* ∈ {.05, .3, .6, .9}；
- H ∈ {不信、新、信}；
- 证据 ∈ {不可得、可感知}；
- ¬*p* 是否已在桌面上；
- 测量：反应（三分类）或产出（*ja* vs bare）。

完整结果见 `oed_cells.csv`。下面是挑出来的 4 个条件，每个覆盖若干对理论。

### X1 反应任务：H 的认识状态 × 可争议度 × 证据可得性

- 被试扮演 H，读到 S 的 *ja p*（以及 *bek p*、bare *p* 作对照），从 {接受 / "Nein" / "Woher soll ich das wissen?"} 中选一个。
- 关键格及其预测（accept / Nein / Woher，prior-predictive）：

| 格 | T1 | T2 | T5 | T6 | 区分 |
|---|---|---|---|---|---|
| H 新，*d*=.05，不可得 | .04/.01/.95 | .68/.20/.12 | .05/.02/.93 | .76/.24/0 | T1、T5 vs T2、T6（JS ≈ .38–.60） |
| H 新，*d*=.9，可感知 | .04/.01/.95 | .29/.06/.65 | .64/.18/.18 | .76/.24/0 | T2 vs T5（K3） |
| H 不信，*d*=.9 | .03/.12/.85 | .06/.36/.58 | .04/.19/.77 | .13/.87/0 | T2 预测不信者对有争议的 *ja p* 说"Woher?"多于"Nein" |
| H 不信，*d*=.05 | .03/.12/.85 | .13/.85/.03 | .04/.19/.77 | .13/.87/0 | T1 vs T2：JS = .41，全表最大之一 |

- "H 不信"那两格是一个尖锐、而且可能出错的预测：在 T2 下，否认气候变化的人听到 *Der Klimawandel ist ja menschengemacht*，更可能回"Woher?"而不是"Nein"。**[弱点]** 这一格依赖两种挑战理由在同一尺度上可比（*d*(1 − *x*) vs 1 − 2*x*）。这个尺度是建模选择，不是任何理论的主张。
- 建议加第四个选项"Ja, und?"。这样 X1 同时检验 J7：在没有话语关系的格里，J7 预测"Ja, und?"多于"Woher?"。

### X2 可感知、不可争议的 *p* 上的纠正（产出）

- 情境：A 说 *Das ist ein Kaninchen*，图里明显是野兔。让被试（S）在 *Nein, das ist ja ein Hase* / *Nein, das ist doch ein Hase* / *Nein, das ist ein Hase* 之间选。与之交叉：*p* 有争议的版本（Grosz 的 Mate-Tee 例），以及 ¬*p* 没被说出的版本。
- 预测，熟悉的 S，P(ja | ja∨bare)：
  - T2：*d* = .05 时几乎不变（.42 → .41）；*d* = .3 时小幅下降（.23 → .18）；*d* = .9 时 *ja* 本来就少（.07 → .08）。K1 在 T2 下的 85% 是方向成立的比例，效应量很小。
  - T3：无论 *d* 如何都大幅下降（.47 → .06）。
  - J4ab：两种情况都下降。
- 它分开 T2、T3 和合取版本，并直接检验 HASE 这个 v4 反例。加上 *doch* 作为选项，还能检验 K&K 的"不正常 → *doch*"。

### X3 话语角色：解释 / 回答 / 孤立

- 同一个 hearer-new、S 是权威的 *p*（例如 *Ich habe ja zwei Katzen*），放在三种语境里：
  - (i) 解释一个 *q*：*Ich kann nicht mitkommen. Ich habe ja zwei Katzen.*（**[待定]** 例句要做 norming）；
  - (ii) 回答一个问题：*Hast du Haustiere? — #Ich habe ja zwei Katzen*；
  - (iii) 孤立出现，对路人。
- 测：可接受度；产出（*ja* / bare / null）；反应（"Ja, und?" / "Woher?" / 接受）。
- 预测：所有认识类理论（J1–J5、J8）在三种语境下给同一个值，因为三种语境的 *d*、access 和 H 的状态都相同；J7 预测 (i) > (ii) ≈ (iii)；J4ab ∧ J7 还预测在 (i) 中"Woher?"率随 *d* 上升。
- 这是**唯一能把关系维度从认识维度里分离出来的设计**。它也直接回应草稿 A6 的 [待定]。

### X4 接受之后：承诺记录和责任

两个子任务：

- **(a) 沉默与撤回。** H 对 *ja p* 或 bare *p* 不反应，或者说了"ok"；之后 H 说 *Das stimmt doch gar nicht*。被试作为旁观者评：H 当初是否同意了 *p*；H 现在是否前后不一；H 是否欠 S 一个解释。
  - 分开 J6（Krifka 式，*ja* > bare）与 J1、v4 D5（*ja* = bare）。也检验 Geurts 的 Acceptance principle 是否对所有 marker 一样。
  - Yates, van Tiel, de Swart & Bary (2026, *Open Mind*) 用 fEMG 测量"感知到的规范违反"，再从中读出被归于对话参与者的承诺。这个范式可以直接用于 (a)，比评分更少依赖元语言判断。
- **(b) standing 失实。** 事后揭示 H 不可能知道 *p*。被试评 S"是否做错了事 / 是否欠道歉"和"说法是否奇怪"。
  - 分开 T2（有责任）与 T6、T6b（只是不适切）。同时让 inclusive 与 mentalist 在 standing 上分开，而不只是在 content 上。

**[待定]** 四个条件全做太大。按区分对象数排序，X1 > X3 > X2 > X4。X1 和 X3 合起来已经覆盖维度 1 的所有理论对；X4 是维度 2 唯一的直接测量。草稿 §5 的设计（marker × H 的认识状态 × 反应）基本就是 X1，补上可得性和"Ja, und?"两项即可。

**[弱点]** 这里的 OED 只做了三件事：边缘化参数、比较格之间的 JS。它没有做序贯设计，没有考虑被试数和链接函数，也没有把理论间的参数共享算进去。按 Myung & Pitt 的做法，下一步应当对每对理论做 model recovery（`design_analysis.py` 的框架可以复用，但它绑定在旧 `commitment_model.py` 上，需要改成 v4）。

---

## 9 新意评估

| | 架构 | 概率听话人 | 反应选择 | 非真值意义 | 我们的差别 |
|---|---|---|---|---|---|
| Asher & Lascarides (2013) | SDRT 的公开承诺（对话语关系），偏好，策略性对话 | 否：摘要说是 symbolic、game-theoretic 的框架 | 没有由证据驱动的接受或拒绝选择（**[未核实：需精读]**） | implicature 的 safety | 我们给承诺加上分级的 liability 和由 H 证据决定的挑战理由；J7 应当借用他们的 relation 承诺 |
| Krifka (2015) | commitment space、denegation、合法的后续 | 否 | 后续是合法性的集合，不是概率 | question tag：提议对方本来就有的承诺（J6 的来源） | 我们把"合法后续"变成 H 的 softmax 选择；J6 的 CG 后果变成 X4 可测的量 |
| Bary (2025) | 共同信念与承诺分开，外加 Kaplanian context | 否 | 否 | — | v4 是她的两套结构的概率实现；两套之间的默认联系由 RSA 推出，不是规定。"单套 vs 两套"可以写成一个可检验的参数（C-box vs C-two-set） |
| Anderson (2021) | 概率化的 CG 和多轮更新 | 是 | 否：没有拒绝、没有承诺 | 否 | 我们加承诺对象、责任和三类拒绝；多轮只用于 E1 |

**明确的新东西：**

1. **把 use condition 写成挑战理由函数。** 文献里"*ja* 的条件"是适切或不适切的二值判断。我们把它写成 H 凭证据挑战某个对象的理由 *w*<sub>T</sub>，由此得出分级的产出、反应分布和社会意义。八种理论共用其余所有机制，只在 *w*<sub>T</sub> 上不同。据我们检索，没有 *ja* 或德语情态小品词的 RSA 模型（检索了 RSA + German modal particle *ja*/*doch*；最接近的是非概率的 Rieser 2017、Schneider 2022）。**[弱点]** 检索不是系统综述。
2. **嵌套比较。** 理论差别 = 参数设置，所以同一份数据可以直接做 Bayes factor 或 LOO，而不是比较写在不同框架里的模型。
3. **三类拒绝作为识别对象的测量**："Nein" → content，"Woher?" → 认识 standing，"Ja, und?" → 关系 standing。Döring (2016) 给了前两者的对立，Viesel (2015) 给了第三者的例子，但都没有当作可测量的选择。
4. **把 *d* 写成可在对话中更新的量**（J4ab），把 Lindner 的"激活"和 Zimmermann 的"证据"统一起来。

**不新的东西，必须正面承认的：**

- 推断说话人假定的 CG（Qing et al. 2016）；
- 多轮 CG（Anderson 2021）；
- 承诺与信念分开（Bary 2025；Geurts SEP §5）；
- 承诺的分级（Malamud & Stephenson 2015 的 force modifier；Lauer 2013；Yates et al. 2026 的实证）。

**时机。** *Theoretical Linguistics* 52 期有一组讨论：Levinson (2026) 主张言语行为不能化归为 context change，Krifka (2026)、Rubio-Fernandez (2026) 回应，Levinson 有 rejoinder。我们的"承诺 + 信念 + 反应"模型可以作为一个可计算的立场进入这场讨论。**[未核实：讨论内容，只确认了题目和 DOI]**

---

## 10 形式化时的解读选择（汇总）

1. **"知道"的代理**：know(*x*) = max(2*x* − 1, 0)（J1、J5、J6）。另一种做法是加一个二值的"H 是否接触过 *p*"变量，但那会引入手设的类别潜变量，违反建模原则。
2. **J3 是否乘 *d***：Jacobs 原文只谈 H 的怀疑。乘 *d* 是 Grosz 的读法（S 的权威让 H 无理由怀疑）。
3. **K&M (2009) 是 S 的态度（"firmly established"）还是 H 的状态**：我们按 Döring 的读法归入 J1。原稿是讲义，没读到。**[未核实]**
4. **K&K 的"可得证据"是否包括 S 的话本身**：决定 J5 在 CAT 上的预测。
5. **Gutzmann 的 UC 内容能否被"Woher?"挑战**：严格版 T6 不能，T6b 能但没有 CG 和责任后果。Döring 的论述支持 T6b。
6. **不同对象的挑战理由放在同一尺度上**：这决定"不信者对有争议的 *ja p* 说'Woher?'还是'Nein'"（X1）。没有任何理论对此表态，是模型自己的承诺。
7. **Viesel 的关系对象是否带认识条件**：纯 J7 不带；J4ab ∧ J7 带。
8. **"*p* 不回答 QUD"在 v4 里如何表示**：需要 QUD 变量。最小做法是 `Context.relation` ∈ {explain, answer, none}，作为可观察的话语状态由实验操纵，而不是潜变量。

---

## 11 弱点与待定

**[弱点]**

- 所有数字都来自 monkeypatch 原型，不是仓库里的测试代码。T4、J2、J7、T6b 只做了纸面推演。
- 预测是分级偏好，文献判断是 #。HASE、BN、Q 的"✗"指的是"模型预测 *ja* 的产出不下降"，不是"模型预测可接受"。需要一个从产出概率到可接受度的链接函数（草稿 §1.3 的弱点同此）。
- 反应模型的 IIA 性质直接决定 W2。换成 nested logit，W2 的形式会变。
- OED 用的是宽参数先验，结果受先验范围影响。只能当作"在哪里看"的指引，不能当作功效分析。
- CAT 的原例语境没有核对。如果原例本身带解释关系，X3 的论证更强；如果是孤立出现，CAT 与 BN 的判断冲突就需要别的解释（例如同事关系与路人关系的差别，即 familiarity）。

**[待定]**

1. v4 的 *ja* warrant 是否改为 J4ab（加 `neg_active`）？代价小，收益是 HASE、Q、K1。
2. J7 的关系维度是进入 proposal 主线，还是写成扩展？本报告认为数据要求它（CAT vs BN）。
3. "box + 推理"是否作为单独配置，从而把维度 2 和维度 3 拆开？
4. X1–X4 选哪两个进入下一轮实验？建议 X1（补"Ja, und?"和可得性）加 X3。
5. 是否请 Döring、Viesel、K. Kaufmann 确认各自理论的读法（草稿 §2 的弱点）？优先 Viesel：J7 是我们最大的扩展。

---

## 参考文献

核实方式：C = Crossref/OpenAlex 元数据，O = 读过原文（PDF），S = 只经他人引用或综述，W = 网页检索确认。

- Anderson, C. J. (2021). Tell me everything you know: A conversation update system for the Rational Speech Acts framework. *Proceedings of the Society for Computation in Linguistics* 4, 244–253. https://aclanthology.org/2021.scil-1.22 [W]
- Asher, N., & Lascarides, A. (2013). Strategic conversation. *Semantics and Pragmatics* 6, art. 2. https://doi.org/10.3765/sp.6.2 [C；只读到摘要]
- Bary, C. (2025). Speech acts, common ground and commitments. *Linguistics and Philosophy* 48(3), 505–526. https://doi.org/10.1007/s10988-025-09434-y [C，读了摘要]
- Bergen, L., Levy, R., & Goodman, N. D. (2016). Pragmatic reasoning through semantic inference. *Semantics and Pragmatics* 9, art. 20. https://doi.org/10.3765/sp.9.20 [C]
- Brown, P., & Levinson, S. C. (1987). *Politeness*. Cambridge University Press. https://doi.org/10.1017/CBO9780511813085 [C]
- Cavagnaro, D. R., Myung, J. I., Pitt, M. A., & Kujala, J. V. (2010). Adaptive design optimization. *Neural Computation* 22(4). https://doi.org/10.1162/neco.2009.02-09-959 [C]
- Clark, H. H., & Marshall, C. R. (1981). Definite reference and mutual knowledge. In Joshi, Webber & Sag (eds.), *Elements of Discourse Understanding*. CUP. [未核实：数据库未命中]
- Degen, J. (2023). The Rational Speech Act framework. *Annual Review of Linguistics* 9. https://doi.org/10.1146/annurev-linguistics-031220-010811 [C]
- Degen, J., & Tonhauser, J. (2021). Prior beliefs modulate projection. *Open Mind* 5. https://doi.org/10.1162/opmi_a_00042 [C]
- Döring, S. (2016). *Modal particles, discourse structure and common ground management: Theoretical and empirical aspects*. Dissertation, HU Berlin（答辩 2016-07-15；edoc 2018）. https://doi.org/10.18452/19449 [O]
- Döring, S., & Repp, S. (2019). The modal particles *ja* and *doch* and their interaction with discourse structure. In *Experiments in Focus*. De Gruyter. https://doi.org/10.1515/9783110623093-002 [C]
- Egg, M., & Zimmermann, M. (2012). Stressed out! Accented discourse particles: The case of *doch*. *Proceedings of Sinn und Bedeutung* 16. [W/O]
- Fang, K., Hawkins, R., Wu, C. M., & Franke, M. (2025). A computational account of epistemic vigilance: Learning from selective truths through Bayesian reasoning. *Proceedings of CogSci* 47. https://escholarship.org/uc/item/5804m2tm [W]
- Farkas, D. F., & Bruce, K. B. (2010). On reacting to assertions and polar questions. *Journal of Semantics* 27(1). https://doi.org/10.1093/jos/ffp010 [C]
- von Fintel, K. (2004). Would you believe it? The King of France is back! In Reimer & Bezuidenhout (eds.), *Descriptions and Beyond*. OUP. https://doi.org/10.1093/oso/9780199270514.003.0009 [C]
- Franke, M., & Jäger, G. (2014). Pragmatic back-and-forth reasoning. In *Pragmatics, Semantics and the Case of Scalar Implicatures*. Palgrave. https://doi.org/10.1057/9781137333285_7 [C]
- Franke, M., & Jäger, G. (2016). Probabilistic pragmatics, or why Bayes' rule is probably important for pragmatics. *Zeitschrift für Sprachwissenschaft* 35(1). https://doi.org/10.1515/zfs-2016-0002 [C]
- Geurts, B. (2019). Communication as commitment sharing: speech acts, implicatures, common ground. *Theoretical Linguistics* 45(1–2), 1–30. https://doi.org/10.1515/tl-2019-0001 [C]
- Geurts, B. (2024). Common ground in pragmatics. *Stanford Encyclopedia of Philosophy*. https://plato.stanford.edu/entries/common-ground-pragmatics/ [O：读了章节结构和 §4–5]
- Ginzburg, J. (2012). *The Interactive Stance*. OUP. https://doi.org/10.1093/acprof:oso/9780199697922.001.0001 [C]
- Grosz, P. G. (2020). Discourse particles. In Gutzmann et al. (eds.), *The Wiley Blackwell Companion to Semantics*. https://doi.org/10.1002/9781118788516.sem047 [C；内容只经转引]
- Gunlogson, C. (2004). *True to Form: Rising and Falling Declaratives as Questions in English*. Routledge. https://doi.org/10.4324/9780203502013 [C]
- Gunlogson, C. (2008). A question of commitment. *Belgian Journal of Linguistics* 22. https://doi.org/10.1075/bjl.22.06gun [C]
- Gutzmann, D. (2009). Hybrid semantics for modal particles. *Sprache und Datenverarbeitung* 33(1–2). [S：经 Viesel 2015、Döring 2016 的书目]
- Gutzmann, D. (2013). Expressives and beyond. In Gutzmann & Gärtner (eds.), *Beyond Expressives*. Brill. https://doi.org/10.1163/9789004183988_002 [C]
- Gutzmann, D. (2015). *Use-Conditional Meaning*. OUP. https://doi.org/10.1093/acprof:oso/9780198723820.001.0001 [C]
- Hawkins, R. D., Franke, M., Frank, M. C., Goldberg, A. E., et al. (2023). From partners to populations: A hierarchical Bayesian account of coordination and convention. *Psychological Review*. https://doi.org/10.1037/rev0000348 [C]
- Jacobs, J. (1991). On the semantics of modal particles. In W. Abraham (ed.), *Discourse Particles*, 141–162. Benjamins. https://doi.org/10.1075/pbns.12.06jac [W；内容经 Döring 转引]
- Karagjosova, E. (2003). Modal particles and the common ground. In *Perspectives on Dialogue in the New Millennium*. Benjamins. https://doi.org/10.1075/pbns.114.19kar [C]
- Kaufmann, M., & Kaufmann, S. (2012). Epistemic particles and performativity. *SALT* 22. https://doi.org/10.3765/salt.v22i0.2635 [C/O]
- Kratzer, A. (1999). Beyond *ouch* and *oops*: How descriptive and expressive meaning interact. Cornell Conference on Context Dependency. [S：经 Zimmermann 2011、Döring 2016 转引；未核实]
- Kratzer, A., & Matthewson, L. (2009). Anatomy of two discourse particles. Handout, SULA 5. [S：经 Döring、Viesel 转引；未核实]
- Krifka, M. (2015). Bias in commitment space semantics. *SALT* 25, 328–345. https://doi.org/10.3765/salt.v25i0.3078 [C]
- Krifka, M. (2026). Speech acts as common ground operations? *Theoretical Linguistics* 52, 77–84. https://doi.org/10.1515/tl-2026-3011 [C]
- Lauer, S. (2013). *Towards a dynamic pragmatics*. PhD thesis, Stanford. https://purl.stanford.edu/kq391rp9905 [W]
- Levinson, S. C. (2026). Why speech acts can't be reduced to matters of context change. *Theoretical Linguistics* 52, 1–19. https://doi.org/10.1515/tl-2026-2001 ；Rejoinder: little common ground on common ground, 145–156. https://doi.org/10.1515/tl-2026-3013 [C]
- Lindner, K. (1991). 'Wir sind ja doch alte Bekannte'. The use of German *ja* and *doch* as modal particles. In W. Abraham (ed.), *Discourse Particles*. Benjamins. https://doi.org/10.1075/pbns.12.07lin [C；内容经 Zimmermann 转引]
- Malamud, S. A., & Stephenson, T. (2015). Three ways to avoid commitments: Declarative force modifiers in the conversational scoreboard. *Journal of Semantics* 32(2). https://doi.org/10.1093/jos/ffu002 [C]
- Mazzarella, D., Reinecke, R., Noveck, I., & Mercier, H. (2018). Saying, presupposing and implicating: How pragmatics modulates commitment. *Journal of Pragmatics* 133. https://doi.org/10.1016/j.pragma.2018.05.009 [C]
- Myung, J. I., & Pitt, M. A. (2009). Optimal experimental design for model discrimination. *Psychological Review* 116(3). https://doi.org/10.1037/a0016104 [C]
- Northrup, O. (2014). *Grounds for commitment*. PhD thesis, UC Santa Cruz. https://escholarship.org/content/qt1ps845ks/qt1ps845ks.pdf [W：日语 *yo*/*ne* 与"承诺的理由"，与 standing 对象最接近的已有工作，值得精读]
- Ouyang, L., Tessler, M. H., Ly, D., & Goodman, N. D. (2018). webppl-oed: A practical optimal experiment design system. *Proceedings of CogSci* 40. [C：OpenAlex/eScholarship]
- Potts, C. (2005). *The Logic of Conventional Implicatures*. OUP. https://doi.org/10.1093/acprof:oso/9780199273829.001.0001 [C]
- Qing, C., Goodman, N. D., & Lassiter, D. (2016). A rational speech-act model of projective content. *Proceedings of CogSci* 38. [未核实：数据库未命中，但被 Degen 2023 引用]
- Repp, S. (2013). Common ground management: Modal particles, illocutionary negation and VERUM. In *Beyond Expressives*. Brill. https://doi.org/10.1163/9789004183988_008 [C]
- Rieser, L. (2017). Discourse particles as CCP-modifiers: German *doch* and *ja* as context filters. In *New Frontiers in Artificial Intelligence* (LNCS), 93–108. https://doi.org/10.1007/978-3-319-50953-2_8 [C]
- Rubio-Fernandez, P. (2026). Common ground and epistemic reasoning: a cognitive-pluralist approach. *Theoretical Linguistics* 52, 85–94. https://doi.org/10.1515/tl-2026-3012 [C]
- Schneider, J. (2022). Three German discourse particles as speech act modifiers. In *Discourse Particles* (Linguistik Aktuell 276), 229–254. https://doi.org/10.1075/la.276.09sch [C]
- Scontras, G., & Tonhauser, J. (2025). Projection without lexically-specified presupposition: A model for *know*. *Proceedings of Sinn und Bedeutung* 29. https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/view/1286 [W]；后续 Scontras & Tonhauser (2026). Predicting within-utterance projection variation. *Meaning* 2. https://doi.org/10.46586/meaning.2026.a2 [C]
- Seemann, H. J., & Scheffler, T. (2025). German modal particles as discourse signals. *Dialogue & Discourse* 16(1). https://doi.org/10.5210/dad.2025.101 [C/O]
- Stalnaker, R. (2002). Common ground. *Linguistics and Philosophy* 25. https://doi.org/10.1023/A:1020867916902 [C]
- Viesel, Y. (2015). Discourse structure and syntactic embedding: The German discourse particle *ja*. *Proceedings of the 20th Amsterdam Colloquium*, 418–427. https://platform.openjournals.nl/PAC/article/view/22343 [W/O]
- Warstadt, A. (2022). Presupposition triggering reflects pragmatic reasoning about utterance utility. *Proceedings of the 23rd Amsterdam Colloquium*. https://doi.org/10.53437/0hvve091 [C]
- Yates, H., van Tiel, B., de Swart, P., & Bary, C. (2026). The effect of hearsay on speaker commitment: An fEMG study. *Open Mind* 10, 1338–1358. https://doi.org/10.1162/opmi.a.382 [C]
- Zeevat, H. (2004). Particles: Presupposition triggers, context markers or speech act markers. In Blutner & Zeevat (eds.), *Optimality Theory and Pragmatics*. Palgrave. https://doi.org/10.1057/9780230501409_5 [C]
- Zimmermann, M. (2011). Discourse particles. In von Heusinger, Maienborn & Portner (eds.), *Semantics* (HSK 33.2), 2012–2038. De Gruyter. https://doi.org/10.1515/9783110255072.2012 [C/O：本报告对 Lindner、Kratzer 的读法主要依赖这一综述]
