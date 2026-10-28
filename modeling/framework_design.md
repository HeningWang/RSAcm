# Framework design: an epistemic-landscape semantics for German consensus markers

Status: design draft, 2026-10-18. It specifies the modelling framework, the phenomenon library, and the cross-validation protocol, and it should be fixed before further model development. Code lives in `modeling/cg_rsa_prototype/` (`principled_model.py` is the current seed).

## 1 Starting observation

Our comprehension Vorstudie gives the starting observation. Presenting a claim as already shared (*ja*) reveals as much persuasive intent as stating that it is generally known (*bekanntlich*), yet persuades more:
- inferred goal: *bekanntlich* − *ja* = −0.6 [−4.0, 2.7];
- adoption: −5.8 [−10.9, −0.9], negative in all 8 leave-one-topic-out folds.

The observation is the entry point, not the target. The target is a semantics for *ja* (with its two attested readings) and *bekanntlich* that is formal, derives these and other documented patterns, and generalises to related items.

## 2 The theoretical problem

- **Truth-conditional analysis.** It fits poorly. *ja p* and *p* have the same truth conditions about the world, yet differ in use, in rejection behaviour ("Nein" targets p, the *ja* content needs "Woher soll ich das wissen?"), in embeddability and in persuasive effect.
- **Use-conditional analysis** (Kratzer 1999; Gutzmann 2009/2015). It captures these differences but treats felicity as a separate dimension, so there is no account of how use conditions enter belief update, how listeners reason about them, or how strong they are.
- **The existing analyses disagree on the condition itself.** Three families are on offer:
  - speaker belief about the hearer or the common ground: Kratzer's "might already know"; Gutzmann's common knowledge or verifiable on the spot; Karagjosova's active common knowledge; Repp and Döring's in the CG but not salient;
  - availability of evidence: Lindner/Zimmermann uncontroversiality; Kaufmann & Kaufmann's "anyone who looked would find out";
  - discourse relation: Viesel's "p justifies another move".

## 3 Proposal: truth conditions over an epistemic landscape

**Epistemic landscape.** Following Stalnaker and Anderson (2021), the common ground is a distribution, here over epistemic landscapes. A landscape E = (w, K_S, K_H, D, c) specifies:
- w: the world, including p;
- K_S: the speaker's evidence about p;
- K_H: what the hearer knows;
- D: the dyadic common ground, i.e. what speaker and hearer jointly take for granted;
- c: the distribution of acceptance of p in the relevant community.

**Lexical entries** are ordinary truth conditions over E. They differ in which component of the landscape they constrain:

| Item | Constrains | Entry (first version) | Literature it formalises |
|---|---|---|---|
| bare *p* | w | p | — |
| *ja p*, weak reading | community accessibility | p ∧ p is established / accessible in c | Kratzer; Lindner/Zimmermann; Kaufmann & Kaufmann |
| *ja p*, strong reading | dyadic CG | p ∧ p ∈ D | Karagjosova; Repp; Döring; Gutzmann |
| *bekanntlich p* | community acceptance | p ∧ c(p) is high | grammis "evidence-emphasising" adverb |
| *doch p* | dyadic CG plus hearer state | p ∈ D ∧ the hearer's current commitments do not reflect p | Lindner; Kaufmann & Kaufmann; Grosz |
| *soviel ich weiß p* | speaker evidence | p ∧ K_S is limited | (wohl as model) |
| *wohl p* | speaker credence | P_S(p) < 1 | Zimmermann |

**Use-conditional behaviour becomes derived, not stipulated.** The components D and K_S are the speaker's own model, and the listener can access them only through the speaker. Under RSA reasoning this predicts:
- **Non-deniability.** Rejecting a claim about the speaker's own model with "Nein" is uninformative, because the speaker is the authority on it. The rational rejection is a meta-move that challenges her model ("Woher soll ich das wissen?").
- **Sincerity governs felicity.** A claim about D is felicitous whenever the speaker believes it, even if the hearer did not know p. This predicts accommodation, and explains "manipulative" uses (Döring 2016), which arise only for items that constrain D.
- **Community claims are checkable.** Claims about c (*bekanntlich*) concern a public quantity of which the hearer is a sample, so the hearer's own ignorance is evidence against them. *bekanntlich* is predicted to be deniable ("Nein, das ist nicht allgemein bekannt"), which is a test of the proposal.
- **The two readings of ja are lexical uncertainty** (Bergen, Levy & Goodman 2016). The listener infers which reading the speaker uses, so context determines how strongly the hearer's own ignorance counts against *ja*.

**Pragmatic principles** (`principled_model.py`):
1. Standard RSA, with informativeness about E plus a goal weight on belief in p.
2. Meanings as truth conditions over E.
3. The hearer is a member of the community, so h ~ c.
4. Testimony is fallible at the literal level (ρ₀) and at the pragmatic level (honest or deceptive speakers).

No at-issue/not-at-issue split, scrutiny thresholds or leak rates are added.

**Free parameters:**
- α, utterance costs, ρ₀, priors over E (topic-level, ideally from norming), and the lexical-uncertainty prior over *ja*'s readings;
- the semantic thresholds in the entries (how established "established" is).

The thresholds are estimated, not set per pattern.

## 4 Phenomenon library

Each phenomenon is stated as a sign or ordering prediction on a model quantity, with its source. Status shows whether it has already informed model development.

| ID | Phenomenon | Source | Model quantity | Status |
|---|---|---|---|---|
| D1 | *ja* ≈ *bek* on inferred goal; *ja* > *bek* on adoption (hearer did not know p) | own comprehension data | L1 goal, belief | development |
| D2 | Presupposition more persuasive than assertion only when content is new | Thoma, Becker & Kißler 2023 | L1 belief by context | development (already used) |
| D3 | Backgrounded falsehoods detected less; gap shrinks for unreliable source | Giunta et al. 2024, 2025 | L1 belief given memory | development (already used) |
| D4 | Presupposer and sayer equally accountable after falsification; implicator less | Mazzarella et al. 2018 | ex-post trust | development (already used) |
| H1 | *ja* is infelicitous as an answer to a wh-question | Zimmermann 2011 | S1 naturalness under QUD p? | held out |
| H2 | *ja* is infelicitous for news to a stranger, but fine for perceivable p ("Es schneit ja!") | Zimmermann 2011; Döring 2016 | S1 naturalness by D and perceptual access | held out |
| H3 | Rejecting *ja*'s content needs a meta-move, while "Nein" targets p; *bekanntlich*'s content is directly deniable | Döring 2016 (ja); bek: prediction | listener rejection choice | held out (bek part is a new prediction) |
| H4 | *ja* is preferred in supporting units (Evidence, Justify, Background) over claims; adding *ja* raises causal readings | Döring & Repp 2019; Seemann & Scheffler 2025 | S1 choice by discourse role (QUD act? vs p?) | held out |
| H5 | A bare assertion of shared information is odd (redundancy) | Kaufmann & Kaufmann 2012 | S1 naturalness of bare when p ∈ D | held out |
| H6 | Manipulative uses occur with shared-knowledge particles, not with speaker-only ones (wohl, schon) | Döring 2016 | strategic-speaker use by item | held out |
| H7 | Consensus messages shift perceived consensus strongly and belief weakly (g ≈ 0.55 vs 0.12) | van Stekelenburg et al. 2022; Većkalov et al. 2024 | L1 consensus vs belief after "many/most believe p" | held out |
| H8 | Marker choice by pragmatic controversy and goal strength | own production data | S1 choice probabilities | held out (separate dataset) |
| H9 | *soviel ich weiß* lowers inferred goal relative to *ja* and *bek* | own comprehension data (sviw condition) | L1 goal | held out |
| N1 | Hearer-knowledge crossover: knowers bek ≥ ja, non-knowers ja > bek | none (new) | L1 belief by h | new prediction for CogSci |
| N2 | *bekanntlich* is deniable with "Nein"; *ja* is not | none (new) | rejection choice | new prediction for CogSci |

## 5 Cross-validation protocol

1. **Freeze before testing.** Fix the lexical entries in Section 3, the principles and the parameter ranges before any held-out phenomenon is modelled. Record the frozen version (commit hash) in this file. First freeze: `8354222c` (framework v1, 2026-10-18). Second freeze: `7aeb1cca` (framework v2, item-specific lexica, 2026-10-18).
2. **Development.** D1–D4 may inform the choice between theoretical variants and the parameter ranges. They are already contaminated, because D2–D4 shaped earlier versions.
3. **Held-out qualitative evaluation.** For each held-out phenomenon H1–H9, compute the share of the development-consistent parameter region in which the predicted sign or ordering holds. Development-consistent means the draws that reproduce D1–D4.
   - Report all phenomena, including failures.
   - A variant is preferred if it predicts more held-out phenomena with fewer free parameters.
4. **Leave-one-phenomenon-out.** As a robustness check, re-derive the development-consistent region with one development phenomenon removed, and test it on the removed one.
5. **Quantitative held-out dataset (H8, H9).**
   - Fit α, ρ₀ and costs on the comprehension data with a likelihood-based link, using topic-level leave-one-out as before.
   - Predict production choice proportions without refitting.
   - The baseline is a per-marker-offset model, which by construction has no production prediction.
6. **Variants compared:** the full model, no self-sampling, no reliability inference, weak-only *ja*, strong-only *ja*, and hard semantics (ρ₀ = 1).

   The theoretical claims are the necessity statements: which assumption a held-out phenomenon requires.

## 6 What counts as an answer

The framework answers the semantic question if:
- one set of entries and principles predicts most held-out phenomena (H1–H9) in the development-consistent region;
- the use-conditional diagnostics (H1–H5) come out of reasoning about which landscape component an item constrains;
- the two readings of *ja* are each supported by different held-out phenomena (for example H2 and H5 for the strong reading, D2 for the weak one), and the listener's inference between them is context-sensitive.

It fails informatively if a held-out phenomenon requires an extra mechanism. That mechanism, such as a discourse-relational component à la Viesel for H4, is then the empirical argument for it.

## 7 Proof of concept (v1, 2026-10-18)

**Implementation.** Framework v1 is `cg_rsa_prototype/landscape_model.py`. It adds two components to `principled_model.py`:
- speaker evidence, used for *soviel ich weiß*;
- the speaker's belief about the hearer.

The phenomenon library is in `phenomena.py`, with lenient sign criteria, and the protocol in `run_protocol.py`. Results are in `results/protocol/heldout.csv`: 400 nuisance draws, shared across variants.

**Held-out phenomena tested:**
- H8: the own production experiment, a separate dataset;
- H9: *soviel ich weiß* lowers inferred goal;
- H5: a bare assertion of shared content is odd.

| Variant | Region | n | H8 (goal, consensus, attenuation all correct) | H9 | H5 |
|---|---|---|---|---|---|
| full (lexical uncertainty over *ja*) | all draws | 400 | 85% | 99% | 100% |
| full | D1-consistent | 309 | 90% | 100% | 100% |
| full | D1–D4-consistent | 19 | 89% | 100% | 100% |
| *ja* weak only | D1–D4-consistent | 121 | 73% | 100% | 0% |
| *ja* strong only | D1–D4-consistent | 0 | — | — | — |
| no reliability inference | D1–D4-consistent | 0 | — | — | — |
| no self-sampling | D1–D4-consistent | 15 | 67% | 93% | 100% |

**Readings.**
- **Production is predicted without fitting.**
  - Stronger goal leads to stronger markers.
  - Higher consensus leads to stronger markers.
  - The goal effect is attenuated when opinions diverge, matching the preregistered `pc_prag × g` interaction (−0.33).
  - Mechanism: a persuasive speaker uses consensus marking because, for a listener who treats each claim as fallible testimony, it counts as evidence. An honest speaker cannot sincerely claim general knowledge when opinions diverge.
- **The two readings of *ja* are each required.** D2 (Thoma) needs the weak reading; H5 (bare redundancy) needs the strong reading. Only the lexical-uncertainty model has a non-empty D1–D4 region in which all held-out phenomena hold. This meets the Section 6 criterion that the two readings are supported by different phenomena.
- **Reliability inference is required.** Without it the D1–D4 region is empty, because Giunta cannot be reproduced.
- **High base rates.** H8, H9 and H5 hold in most of parameter space. They are robust consequences of the principles rather than products of fitting to the development data, and the development data raise H8 only modestly (85% → 90%).

**Honesty notes.**
1. **One structural correction was made after a first look at H8 at default parameters.** In the production contexts, the consensus level was told to both interlocutors, so it is modelled as common ground (`known_consensus`). Without this, informative speakers used *bekanntlich* to convey consensus, and the goal effect came out negative. The correction follows from the experimental instructions and involved no parameter tuning, but H8 is not fully blind.
2. **The strict D1–D4 region of the full model is small** (19 of 400), mainly because D2 (Thoma) holds in only 10% of draws.
3. **Criteria are signs only.** No quantitative fit to H8 has been attempted yet.

### 7.1 Full held-out run (automated, 2026-10-18)

Ten held-out phenomena have now been tested; the details are in `RESEARCH_LOG.md`, under "Summary of the automated run", and in `cg_rsa_prototype/results/protocol/fig_heldout_overview.png`.

- **Results in the full model's D1-consistent region:**
  - eight of ten hold in at least 85% of draws;
  - H6 fails its preregistered criterion;
  - the quantitative production transfer fails.
- **The strong reading of *ja* is required by three independent held-out phenomena** (H5, H1, H3), and the weak reading by D2. This is the central evidence for lexical uncertainty over *ja*'s two readings.

### 7.2 Framework v2: item-specific lexica (2026-10-18)

**Change from v1.**
- Presupposition triggers (*auch*, *wieder*, factives) get their own utterance, with the weak meaning (p is established).
- *ja* keeps lexical uncertainty between its weak and strong readings.
- Each paradigm declares its alternative set. Thoma, Giunta and Mazzarella compare presupposition with assertion, so D2–D4 use {null, bare, presup, bek, many, sviw}; all *ja* phenomena use the v1 set and are numerically identical to v1, as a regression test confirms.

**Results** (`cg_rsa_prototype/results/protocol/heldout.csv`, 400 draws). The D1–D4-consistent region of the full model grows from 19 to 128 draws. Within it:
- H8 94%;
- H9, H5, H1, H4, N2, H2 100%;
- H3 98%;
- H7 84%;
- H6 29% (still failing as preregistered).

**Revised theoretical conclusion.** In v1 the weak reading of *ja* looked necessary because D2 (Thoma) needed it. That was an artefact of using *ja* as the stand-in for presupposition triggers in general. In v2:
- *ja* strong only has a non-empty D1–D4 region (133 draws) and passes every held-out phenomenon;
- *ja* weak only still fails H5, H1 and H3.

The data now favour a strong reading of *ja* (Karagjosova, Döring, Gutzmann: p is shared with the hearer), with the weak reading carried by presupposition triggers. Lexical uncertainty over *ja* is not required by the current phenomena.

**New discriminating prediction N4.** Does *ja* itself persuade more than a bare assertion when p is new to the hearer? Across 150 nuisance draws:

| Reading | Share of draws with *ja* > bare | Median difference |
|---|---|---|
| strong only | 1% | −.033 |
| lexical uncertainty | 29% | −.009 |
| weak only | 75% | +.006 |

Design A of the planned experiment (bare / *ja* × hearer knowledge) tests this directly.

### 7.3 Reasoning ablations (2026-10-18, after the v2 freeze)

`literal_speaker` and `literal_listener` (see `RESEARCH_LOG.md`) separate the phenomena that follow from the lexical entries from those that need pragmatic reasoning:
- **Literal consequences:** the diagnostics (H1, H2, H4, H5 for the speaker; H3, N2, H7 for the listener) and D2.
- **Need reasoning:** goal inference, production, vigilance (D3, D4) and the *ja*/*bek* persuasion asymmetry.

A float-tie correction of the sign criteria makes self-sampling necessary for D2 (the no-self-sampling region is now empty).

### 7.4 Disjunctive reading of *ja* (2026-10-28, after the v2 freeze)

`ja_disjunctive` (p ∧ (h ∨ c ≥ θ_w), after Gutzmann and Lindner/Zimmermann) fails H5, H1 and H3 like weak-only. It predicts *ja* > bare for hearer-new p (N4: 75% of draws). The data therefore favour a condition on the hearer's knowledge alone.

## 8 Immediate next steps

1. **Quantitative held-out test of H8.**
   - Fit α, ρ and the costs on the comprehension data.
   - Predict production choice proportions per condition, without refitting.
   - Compare against the observed condition means.
2. **Investigate why D2 (Thoma) is rare in the full model.** It is the main reason the strict region is small.
3. **Remaining held-out phenomena**, which need further landscape components:
   - H1 (wh-answers) and H4 (supporting units) need the discourse role (QUD);
   - H3 (rejection) needs a hearer-rejection choice;
   - H2 needs perceptual access;
   - H6 needs *doch*, *wohl* and a strategic speaker type.

   Add the components, then freeze before evaluating.
