# 模型定义：组件与理论的对应（2026-11-28）

依据：`modeling/mentalist_cg/commitment_v4.py`（v4.7）。结果见 `v43_results.md` §7–8。做法与 RSAop 相同：每个理论来源对应一个组件，变体只开关这一个组件，其余不变（matched comparison）。

## 第一层：common ground 的理论 → 推理组件（主问题）

| 组件 | 模型中的内容 | 对应理论 | 开关 |
|---|---|---|---|
| 对他人的渐变信念 | S 对 L 信念的分布 P(x_L \| x_S, o)：陌生人从群体推，熟人从信号 *o* 推，自己的信念也算证据 | mentalist（Geurts 2024 §3；Clark & Marshall 1981） | `hearer_model`：`belief` / `record` |
| 承诺 | liability、更正义务、blame、公开记录（D5） | normative（Geurts 2019；Krifka 2015；Lauer 2013） | `accountability` |
| 对彼此的推理 | S 预期 L 的反应；L 反推 S 的信念和目标 | RSA（Frank & Goodman 2012） | `infer_speaker` |
| 对齐 | S 希望 L 正确读出 S 对 L 的预设 | 推理层：关于信念的高阶推理 | `cg_alignment` |
| standing 对象 | 标记词承诺 *p* 的来源（自己 / L / 公众） | 与 container 相对 | `standing` |

四个模型：
- **inclusive**：全部组件。
- **mentalist**：去掉承诺。
- **normative**：去掉渐变信念，S 只看公开记录，保留推理。决定：Geurts 的 normative view 不否认推理，否认的是 CG 由信念构成。
- **container**：去掉信念、承诺、standing 和推理。

## 第二层：*ja* 的分析 → 词库条件（RQ4）

| 分析 | 条件 | 模型中的写法 | `ja_condition` |
|---|---|---|---|
| 我们的条件 | S 承诺"L 会无争议地接受 *p*" | 挑战依据 d·(1 − 基于 L 自身依据的接受度) | `acceptance` |
| Lindner 1991；Zimmermann 2011 | L 没有理由怀疑 *p* | d·(1 − x_L) | `doubt` |
| Kaufmann & Kaufmann 2012 | *p* 已在 CG 中 | 1 − e_L | `cg` |
| Döring 2016；Gutzmann 2015 | use-condition | S 按条件不成立的程度付代价，不随可争议度变化，不承担被挑战的 liability；*Woher* 仍然可能 | `expressive` |
| Viesel 2015 | *p* 是 background 而非 news | 未表示：需要话语结构变量。决定：作为范围限定写入 limitations | — |
| Repp 2013 | CG management | 与我们的条件最接近，作为先例引用 | — |

我们的贡献不是一个新条件：它的内容与 Zimmermann 接近。贡献在于把条件当作承诺放进推理中，而不是写在词库里。

## 第三层：共享部分（不检验）

目标 g、三种反应、标记词成本、信念汇合（pooling）、世界知识（L 知道 *p* 的可能性、可争议度、公众接受度；由 LLM 估计、norming 校准）。

## 观察 → 组件（模拟结果）

| 观察 | 现象 | 所需组件 |
|---|---|---|
| Obs 1、6 冗余 | P6 | 对齐（推理层），承诺辅助 |
| Obs 2 news | R2 | standing；K&K 条件失败 |
| Obs 3 Mate-Tee | R5 | 承诺；K&K 条件失败 |
| Obs 4 父亲的句子 | — | 未表示（Viesel） |
| Obs 5 *Woher* | R1 | standing，所有非 container 模型都有 |
| Obs 7 实验 | C2、E2、C5 | 推理；C5 还需要渐变信念 |

## 尚未区分的对比

- 我们的条件与 expressive：现有现象无法区分，需要一个改变可争议度、保持 S 信念不变的实验。
- 信念与承诺：需要 listener 信念 × listener 公开立场的 2×3 实验。
