# Research log: epistemic-landscape RSA for German consensus markers

Purpose: hand-off state for automated research runs. Read this file first after a context reset, together with `modeling/framework_design.md` (framework, phenomenon library, protocol) and `modeling/cg_rsa_prototype/README.md` (model history).

## Ground rules (from the author)

- **Simple principles.** A good RSA model explains a complex-looking phenomenon from a few simple, cognitively plausible pragmatic principles. Do not add stipulated distinctions or stages: no hard at-issue / not-at-issue split, no per-layer thresholds, no leak rates. Theoretical assumptions are implemented as model variants and compared.
- **Framework before data.** The framework is fixed independently of particular observations and tested by cross-validation on held-out observations not used to build it.
- **Lenient success.** One or two self-consistent held-out generalisations count as a proof of concept; not every phenomenon needs to work. Report failures plainly.
- **Mark built-in results.** Mark what is derived and what is built in, and record any change made after looking at a held-out phenomenon.

## Current framework (v2; v1 kept for reference)

- **Code.** `modeling/cg_rsa_prototype/landscape_model.py`, with phenomena in `phenomena.py` and the protocol in `run_protocol.py`.
- **Frozen.** First freeze at commit `8354222c` (2026-10-18).
- **Principles:**
  1. RSA speaker: informativeness about the epistemic landscape, plus a goal weight β on belief in p.
  2. Truth-conditional meanings over the landscape:
     - ja has a weak reading (p is established in the community) and a strong reading (the hearer knows p), with lexical uncertainty over the two;
     - bek: p is generally known;
     - many: many accept p;
     - sviw: the speaker's evidence is limited.
  3. The hearer is a sample of the community.
  4. Fallible testimony, at the literal level (ρ, which depends on the speaker's evidence) and the pragmatic level (honest or deceptive speakers).

## Results so far

- **Proof of concept** (`results/protocol/heldout.csv`). In the region consistent with the own comprehension data, the full model predicts:
  - H8, the qualitative production patterns (goal, consensus, attenuation): 90%;
  - H9, soviel ich weiß lowers inferred goal: 100%;
  - H5, bare assertion of shared content is odd: 100%.
- **Lexical uncertainty is necessary.** Thoma needs the weak reading of ja; bare redundancy needs the strong one.
- **Reliability inference is necessary.** Giunta cannot be reproduced without it.
- **Caveat on H8.** It received one structural correction after a first look: the consensus level is common ground in the production contexts.

## Queue: things testable now

Status: `todo` / `running` / `done` / `blocked`.

| # | Task | What it needs | Status |
|---|---|---|---|
| Q1 | H8 quantitative: fit α, ρ and the costs on comprehension cell means (goal ↔ E[β], adoption ↔ P(p)), then predict production choice proportions per condition (pc_prag × goal × topic) without refitting; compare with an intercept-only baseline (marginal choice rates) | `data/production_exp.csv`, `analysis/comprehension_exp/data/analysis_data.csv` | done (fails quantitatively) |
| Q2 | Diagnose why D2 (Thoma) is rare in the full model (10%); report which principle or parameter limits it | protocol samples | done |
| Q3 | H7: consensus messages ("many believe p") shift perceived consensus more than belief | existing `many` utterance | done (sign yes, ratio off) |
| Q4 | H1 and H4: add a QUD component (p? vs act?); test that ja is degraded as the answer to p? and preferred when p is a reason for act | model extension | done |
| Q5 | H3 and N2: add a hearer rejection choice (accept / "Nein" / "Woher soll ich das wissen?"); test that ja content draws meta-rejection and that bek is deniable with "Nein" | model extension | done |
| Q6 | H2: perceptual access ("Es schneit ja!") versus news to a stranger | model extension (speaker knows the hearer can verify) | done |
| Q7 | H6: manipulative use with shared-knowledge items but not with speaker-only items (sviw, wohl) | deceptive speaker × item | done (fails as preregistered) |
| Q8 | Write up: update `framework_design.md` §7 and the README; decide what goes into the SCiL outline | — | done |

## Decisions log

- **2026-10-18.** Production contexts treat consensus as common ground (`known_consensus`). This follows the experimental instructions and was applied after a first look at H8.
- **2026-10-18.** Success criteria for held-out phenomena are signs or orderings only (lenient).

## Results by task

### Q1: quantitative held-out production prediction (2026-10-18)

- **Script and outputs:** `run_q1_production.py`, writing to `results/q1/`.
- **Comprehension fit:** 3000 random draws, top 5% kept as an ensemble. Best fit: R² = .90 for goal and .74 for adoption.
- **Held-out production fit** (640 choices, a-priori mapping from `phenomena.py`): the log likelihood is worse than the uniform baseline for every model version. Values relative to uniform (−703):
  - ensemble: −740;
  - best fit: −1168;
  - default parameters: −779.
- **Qualitative ordering transfers.** The correlation of predicted with observed condition-wise marker strength is .96 (best fit) and .80 (ensemble).
- **Post hoc** (one lapse parameter fitted on production): the best fit reaches 32% of the explainable log likelihood, against 77% for the 2-parameter overall-choice-rate baseline. The ensemble with lapse is no better than uniform.
- **Diagnosis:**
  1. **Costs are not identified by comprehension.** The production base rates (bek > ja > sviw overall) are governed by utterance costs.
  2. **bek under high controversy is underpredicted.** The model gives about 18% against 41–45% observed, as anticipated before evaluation. A likely theoretical reason: pragmatic controversy manipulates the *local* environment, whereas bekanntlich refers to *general* public knowledge. This suggests two community levels (local CG vs society), an idea formed after seeing the data.
  3. **Choices are too sharp:** α fitted to comprehension is high.
- **Conclusion:** the qualitative transfer holds and the quantitative transfer fails. This is consistent with the comprehension/production inconsistency documented by Cremers et al. (2023).

### Q2: why D2 (Thoma) is rare in the full model (2026-10-18)

- **Main limiting factor: the strong reading of ja.** Rank correlation of the advantage with the strong-lexicon prior is −0.37. "The hearer already knows p" is falsified for a hearer who has never heard of p, so it removes the accommodation advantage. With the weak reading only, D2 holds in 57% of draws instead of 10%.
- **The advantage also needs:**
  - a high consensus prior (+0.50 / +0.61), so that p is plausibly established, which fits Thoma's materials;
  - speaker fallibility (eps_strong, +0.24).
- **Modelling inaccuracy found.** Generic presupposition triggers (*auch*, *wieder*, factives) were represented by ja with lexical uncertainty. They do not claim that the hearer knows p.
- **v1.1, post hoc and principled: item-specific lexica.** Presupposition triggers carry the weak reading; only ja has lexical uncertainty. Evaluated on the existing protocol samples:
  - the D1–D4-consistent region grows from 19 to 52 draws (of 400);
  - held-out rates in that region: H8 94%, H9 100%, H5 100%.
- **Status of the change:** recorded as v1.1. The frozen v1 code is unchanged; implement v1.1 as an explicit separate presupposition utterance before the next freeze.

### Q3: H7 consensus messaging (2026-10-18)

- **Result:** in the full model's D1-consistent region, a message that many accept p shifts perceived consensus more than belief, with both shifts positive, in 85% of draws. The sign holds.
- **Size is off:** the median ratio of belief shift to consensus shift is .85 (q10–q90: .67–1.05), against roughly .2 in the meta-analyses (g = .12 vs .55; ratios of raw shifts and of standardised effects are only roughly comparable).
- **Diagnosis:** the model ties consensus directly to truth (P(p | c) linear), so consensus information carries too far into belief. Real listeners' beliefs are anchored by prior attitudes, which the model does not represent.
- **Partly built in:** the sign follows from the c → p link.

### Q4: H1 (ja in wh-answers) and H4 (ja in supporting units) (2026-10-18)

- **No QUD module was needed.** Both phenomena follow from ja's epistemic content:
  - **H1:** asking a question reveals that the asker does not know p, so the speaker's belief that the hearer knows p is about .02. Goal and consensus are held equal across contexts.
  - **H4:** evidence is typically established (consensus .8) and the claim argued for is contested (.3).
- **Results.** In the full model both hold in 100% of draws, in every region; they are robust consequences, not fitted.
  - **H1 requires the strong reading of ja:** the weak-only variant gives 0%. With H5, two independent held-out phenomena now need the strong reading, and D2 (Thoma) needs the weak one.
  - **H4** holds in about 80% with the weak reading only.
- **New discriminating prediction (N3).** On this epistemic account, ja's discourse-role preference should vanish when the conclusion is itself established ("Das ist ja klar"). Viesel's relational account predicts that the preference persists. This can be tested in a production or rating study.

### Q5–Q7: rejection targets, perceivable p, manipulative use (2026-10-18)

- **Rule used for rejections:** a hearer objects to the conjunct she most doubts. This is the only rule added.
- **H3** (Döring: ja's content is rejected with "Woher soll ich das wissen?", not "Nein"). Full model 98%; ja weak only 10%. This is the **third** held-out phenomenon that requires the strong reading, after H5 and H1.
- **N2** (new): a hearer who did not know p doubts bekanntlich's consensus claim more than p. It holds at 100%. Self-sampling drives its size: at default parameters the doubt is .67 with self-sampling and .31 without.
- **H2** ("Es schneit ja!" vs news to a stranger): 100%. Same mechanism as H1 and H5 (the speaker's belief about the hearer), so it is not independent evidence.
- **H6** (manipulative use with shared-knowledge items, not speaker-only items) **fails as preregistered**: 30%, because the criterion required a non-positive excess for soviel ich weiß.
  - Medians in the D1 region: deceptive speakers' excess use of ja is +.17, of soviel ich weiß +.03.
  - The relative version (post hoc) holds in 76%.

## Summary of the automated run (2026-10-18)

Figure: `results/protocol/fig_heldout_overview.png` (D1-consistent region). Table: `results/protocol/heldout.csv`.

| Held-out | Full model (D1 region) | Needs | Note |
|---|---|---|---|
| H8 production, qualitative | 90% | — | quantitative transfer fails (Q1) |
| H9 sviw lowers goal | 100% | — | |
| H5 bare redundancy | 100% | strong reading | |
| H1 ja in wh-answers | 100% | strong reading | |
| H3 meta-rejection of ja | 98% | strong reading | |
| H4 ja in supporting units | 100% | — | epistemic account; N3 distinguishes it from Viesel |
| H2 perceivable vs news | 100% | — | not independent of H1/H5 |
| H7 consensus messaging | 85% | — | size off (belief shift too large) |
| H6 manipulative use | 30% | — | fails as preregistered; 76% under the post hoc relative criterion |
| N2 bek deniable (new) | 100% | self-sampling (size) | |

- **Necessity results, at the level of the D1–D4-consistent region:**
  - weak reading: needed for D2 (Thoma);
  - strong reading: needed for H5, H1 and H3;
  - reliability inference: needed for D3 (Giunta);
  - only the full lexical-uncertainty model has a non-empty D1–D4 region (19 draws in v1, 52 with the v1.1 item-specific lexica).
- **What the result does and does not show:**
  - most held-out phenomena are robust consequences of the principles (high base rates across all draws), not products of fitting;
  - the quantitative comprehension → production transfer fails;
  - H7 has the wrong size, and H6 fails its preregistered criterion.
- **Built-in or post hoc elements:**
  - the H7 sign;
  - consensus as common ground in production contexts (decided after a first look at H8);
  - v1.1 item-specific lexica;
  - H6 under the relative criterion.

## Next steps (open)

1. **Implement v1.1** (a separate weak presupposition utterance; only ja has lexical uncertainty) and **freeze v2**.
2. **Quantitative production.** Try the two-community idea (local CG vs society for *bekanntlich*). Either let the production data identify the costs and treat comprehension as the held-out set, or obtain cost priors from production norms.
3. **H7 size:** add prior-attitude anchoring, i.e. a listener's own prior belief entrenchment.
4. **New predictions for CogSci:**
   - N1: hearer-knowledge crossover;
   - N2: bek deniable;
   - N3: no discourse-role preference for established conclusions.

## Framework v2 (2026-10-18)

- **Change:** item-specific lexica, so presupposition triggers have the weak reading only and *ja* keeps lexical uncertainty. Each paradigm has its own alternative set. On *ja* paradigms v2 is identical to v1 (regression test).
- **Results:** the D1–D4 region of the full model holds 128 of 400 draws (v1: 19). Held-out rates in that region: H8 94%; H9, H5, H1, H4, N2, H2 100%; H3 98%; H7 84%; H6 29%.
- **Revised conclusion.** The v1 evidence for the weak reading of *ja* came from D2 and was an artefact of conflating *ja* with presupposition triggers. In v2:
  - *ja* strong only passes everything (D1–D4 region of 133 draws);
  - *ja* weak only fails H5, H1 and H3.
  - The current phenomena therefore favour a strong reading of *ja*, with presupposition triggers carrying the weak reading.
- **New prediction N4.** *ja* versus bare persuasion for hearer-new p:
  - strong only: *ja* < bare (1% of draws positive);
  - weak only: *ja* > bare (75% positive).
  - This decides whether the weak reading of *ja* is needed; test it in CogSci design A.
- **Freeze:** v2 is frozen at commit `7aeb1cca`.

## Reasoning ablations and tie correction (2026-10-18)

- **Ablations** (`run_ablation.py`, `results/ablation/`; same 400 draws as the protocol). Two variants were added after the v2 freeze; the frozen variants are unchanged:
  - `literal_speaker`: true utterances at least cost, with no informativeness or goal term;
  - `literal_listener`: the listener is L0 (fallible testimony) and draws no inference about the speaker's type, goal or reading.
- **Result: a division of labour.**
  - **Literal consequences of the lexical entries:** H5, H1, H4 and H2 hold for a literal speaker (100%). H3, N2 and H7 hold for a literal listener (90–100%). D2 (Thoma) holds at L0 in 99% of draws (full model: 54%).
  - **Needs reasoning:** goal inference (D1 goal, H9) and production (H8) need a goal-directed speaker. D3 and D4 need inference about reliability. The D1 persuasion asymmetry needs listener inference about honesty: a literal listener gives 57% of draws, median +.003 (full model +.113). It does not need a goal-directed speaker: with a literal speaker it holds in 100% of draws.
- **Tie correction.** The sign criteria in `phenomena.py` now use a tolerance (`TOL = 1e-9`). Before, float noise around exactly-zero differences counted as passes. This changed three frozen-variant numbers; full and strong-only are unchanged:
  - no_self_sampling: D2 41% → 0%, so its D1–D4 region goes from 45 to 0. Self-sampling is necessary for D2.
  - no_reliability: D4 27% → 0% (its region was already empty because of D3).
  - ja_weak_only: H4 in the D1–D4 region 71% → 51%.
- **Paper:** the CogSci draft has a new "What pragmatic reasoning adds" section, and the title now names common ground management.

## Disjunctive reading of ja (2026-10-28)

- **Variant:** `ja_disjunctive` (post-freeze; frozen variants are byte-identical). *ja* = p ∧ (h ∨ c ≥ θ_w), the disjunctive condition of Gutzmann (common knowledge or verifiable on the spot) and Lindner/Zimmermann (shared, or the hearer has sufficient evidence). Run with `run_ablation.py --set readings`, results in `results/readings/`.
- **Result:** it fails the same phenomena as weak-only. In the D1–D4 region (126 draws): H5 0%, H1 0%, H3 2%, H4 52%. Whenever p is established the disjunction is true whatever the hearer knows, so it cannot explain *ja*'s oddness in answers about well-known facts.
- **N4** (`run_n4.py`, now 400 draws, with disjunctive added; earlier rows unchanged). Share of draws in which *ja* beats bare for hearer-new p:
  - strong 1.5% (median −.033);
  - weak 75.5% (+.007);
  - disjunctive 75% (+.006);
  - full 24% (−.010).
  
  The CogSci draft's "150 draws" was corrected to 400.
- **Paper:**
  - persuasion is reframed as the measurable case of CG marking;
  - the attributions of the *ja* readings are corrected: Gutzmann/Zimmermann are disjunctive, not strong;
  - a cross-linguistic note is added (Zimmermann 2011; Kroll & Roberts 2019, verified);
  - the paper now says the entries are facts about epistemic states, with the CG as the listener's distribution over landscapes;
  - Figure 1 has a disjunctive row.
