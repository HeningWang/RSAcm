# Blueprint: claims register and research pipeline for commitment RSA

Purpose: keep the project state outside any one conversation. Each claim is a node with dependencies, a machine check and a status, following the Fermat's Last Theorem formalisation (Anthropic, September 2026). There, agents worked from a graph of theorem statements with a mechanical checker as ground truth, and early attempts failed when agents lost track of the project state.

## 1 How the pipeline maps onto this project

| FLT formalisation | This project |
|---|---|
| Lean checker as ground truth | `pytest` plus the coverage sweep (`run_coverage.py`); later held-out ELPD on participant data |
| blueprint: graph of theorem statements | this file: claims C1–C12 with dependencies |
| statements and proofs in separate files | a claim's statement here; its evidence in tests, `results/` and commits |
| natural-language description of each statement | the "Claim" column, which agents search to reuse results |
| dozens of agents working in parallel on open nodes | one agent per open claim, e.g. a model variant, a diagnostic or a literature check |
| agents refereeing each other's work | adversarial check of every closed claim: is the result built in, stipulated or fragile across parameters? |
| occasional high-level human instructions | Hening sets priorities and decides theoretical choices; agents do not change the use-case list or the success criteria |

**Why progress has been slow so far.** Every step ran in sequence in one conversation, and the use cases were not machine-checkable until today. Design questions were settled ad hoc, and each change was evaluated by hand, while literature checks stalled on publishers that block automated access. Every use case is now a signed diagnostic, the model space is a set of switches, and a sweep takes about a minute, so open claims can be worked on in parallel and checked mechanically.

**Rules agents follow.**

- The use-case list (`use_cases.py`) and the pass criteria change only on Hening's instruction.
- Any result obtained after looking at a diagnostic is marked post hoc.
- A claim is closed only when its check runs green from a clean checkout and a referee has tried to break it.
- A novelty claim needs a documented search: queries, databases, the closest works read in full, and a dated verdict.

## 2 Claims register (2026-11-23)

Status: `open` / `in progress` / `checked` (machine check green) / `refereed` (survived adversarial review) / `refuted`.

| ID | Claim | Depends on | Check | Status |
|---|---|---|---|---|
| C1 | The four CG theories are nested settings of one model, and inclusive defaults reproduce v3b | — | `test_theories.py` | checked |
| C2 | Box cannot produce informative *ja* (D2) for any parameters | C1 | sweep: 0/400 with the strong lexicon; an analytic proof is still to be written | checked (numerical) |
| C3 | The mentalist layer is necessary for D2, D1a, P1 and P4 | C1 | sweep: box and commitment fail these | checked |
| C4 | Accountability is necessary for P3 and improves H8r and D4 | C1 | sweep: P3 .83 vs .07; H8r .99 vs .90; D4 .93 vs .72 | checked; D4 needs a quantitative criterion |
| C5 | The strong lexicon of *ja* is necessary: weak and disjunctive readings give an empty all-observed region | C1 | factorial sweep: 0 for every weak and disjunctive model | checked; the weak reading is a strawman (see §3) |
| C6 | Self-sampling is necessary: without it the all-observed region shrinks from .22 to .07 (inclusive) | C1 | factorial sweep | checked |
| C7 | Inclusive/strong/self-sampling has the largest all-observed region among the 24 models | C3–C6 | `results/coverage/factorial_summary.csv` | checked |
| C8 | No published RSA model treats commitments as states separate from beliefs, rejectable and carrying liability | — | documented search | checked with one narrowing: Asher & Lascarides (2013) already separate commitment from belief game-theoretically (see §4); two papers still need library access |
| C9 | Speaker inference is needed to fit the existing data; accountability is not identified by them | *soviel ich weiß* entry, rating link | 5-fold participant CV (`results/fit_existing/`): mentalist −488.7, inclusive −490.4, box −510.9, commitment −511.5, cell means −523.6; production at baseline for all | checked (29 of 48 optimisations stopped at the iteration limit) |
| C10 | The existing design cannot separate inclusive from mentalist; a design with response choice or blame can, ratings alone cannot | C9 | model recovery with the fitted parameters (`results/design_analysis/`) | checked (fixed-parameter recovery, optimistic) |
| C12 | Local vs public consensus does not improve the fit, and the existing data cannot tell weak from strong *ja* | a second community level | CV (`results/fit_existing/two_level/`): two-level −8 to −9 vs single-level; weak vs strong ±0.7 | checked (provisional: 44 of 48 optimisations at the iteration limit; models not nested) |

## 3 Known weaknesses that a referee should attack

- **Weak reading of *ja*.** The weak reading commits to "p is established", which the toy scores as the consensus share c, the same as *bekanntlich*. Weak *ja* is therefore lexically identical to *bekanntlich* apart from cost, so C5 is partly built in until C12 provides a fair test.
- **D4 sign test.** It is lenient, and the mentalist variant passes it in 72% of draws.
- **The H5 bottleneck** (32%) depends on the speaker's memory accuracy.
- **Built-in direction.** The detection asymmetry (introspection = 1, world = d) builds in the direction of the P3 and H8r results. Its justification is that L knows its own mind, but a referee should check that no other ingredient produces these results on its own.

## 4 Novelty search record (C8)

Searches on 2026-11-23 used OpenAlex, Semantic Scholar and two extended web searches.

**Works read.**

- **Anderson (2021, SCiL).** "Public commitments" is used only as an informal name for the CG distribution (Stalnaker's container view), and acceptance and private belief are separated only by learning rates, with no commitment objects, rejection moves or accountability.
- **Bingham (2026, arXiv 2608.08663).** Grounding of referring expressions. It uses no RSA, and its Γ/Ξ/Ω are the listener's own commitments.
- **Geurts (2024, SEP).** The synthesis of mentalist and normative views is explicitly left open (§5).

- **Asher and Lascarides (2013, *Semantics and Pragmatics* 6).** This is the closest precursor (full text read). In their interpretation games, the receiver infers by Bayes' rule over hidden speaker types which message the speaker publicly committed to. They separate *safety* (whether content is part of the public record, i.e. not deniable) from *credibility* (whether the commitments can be believed). The idea that commitment and belief come apart under Bayesian inference about the speaker is therefore theirs. Their model uses pure-strategy equilibria and a symbolic implementation (SDRT, CP-nets), not graded soft-max RSA, and it is not fitted to data. It has no liability that depends on whether the addressee can check a content, no acceptance or rejection moves by the hearer, and no treatment of common ground management or discourse particles.
- **Scontras and Tonhauser (2025, *Sinn und Bedeutung* 29).** An RSA model of projection for *know* based on QUD and the speaker's private assumptions, with no commitment layer (abstract and secondary reports).
- **Franke and Snider, CRC 1718 project A1.** The project description plans Bayesian, resource-rational models of reasoning about common ground. No publication with a commitment layer was found; the related paper "Act or Clarify?" (2026) concerns uncertainty and cost in clarification.

**Not readable from here** (publisher blocks or login): Lee and Pinker (2010), which is game-theoretic and not RSA according to its abstract and secondary sources, and the 2025 *Linguistics and Philosophy* paper. Lauer (2013), Krifka (2015) and Malamud and Stephenson (2015) are formal-semantic and decision-theoretic work on commitments without RSA, and still need a check for probabilistic components.

**Verdict (2026-11-23).** The claim "nobody has combined commitments with Bayesian pragmatics" is false because of Asher and Lascarides (2013). The defensible claim is narrower and still new as far as the searches show: the first RSA model with a commitment record separate from belief. In that model the liability of a commitment depends on who can check it, hearer acceptance and rejection are moves governed by the same principle, and the model is fitted to experimental data on common ground management. Asher and Lascarides (2013) must be cited as the main precursor. Before submission, Hening should read Lee and Pinker (2010) and the 2025 *Linguistics and Philosophy* paper through library access.
