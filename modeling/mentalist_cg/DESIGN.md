# Framework v3 draft: commitment + mentalist common ground in RSA

Status: prototype, 2026-11-23. Code: `commitment_model.py` (model and the four theory variants), `use_cases.py` (diagnostics), `run_coverage.py` (parameter sweep, results in `results/coverage/`). There are 25 tests; run `pytest` in this folder. `mentalist_model.py` is the earlier belief-only step (v3a). Framework v2 (`../cg_rsa_prototype/`, frozen at `7aeb1cca`) is untouched.

## 1 Starting point

Geurts (2024), the SEP entry "Common Ground in Pragmatics", distinguishes three views of common ground:

- **container view** (Stalnaker): a set of worlds or propositions;
- **mentalist view**: mutual belief, bounded in practice at a few orders (Bach & Harnish 1979);
- **normative view**: mutual commitment.

For the normative view he proposes an Acceptance principle, C_xy(p) → C_yx(C_xy(p)), from which it follows that shared and mutual commitment coincide (§4.2). In §5 he argues that the mentalist and normative views complement each other, that mutual commitment and mutual belief agree "by default", and that a synthesis of mentalist and normative pragmatics is still missing. The searches run so far (OpenAlex, Semantic Scholar) found no RSA model that keeps commitments as states separate from beliefs. The closest precursor is Asher and Lascarides (2013), who separate public commitment from belief in Bayesian signalling games, but without RSA, checkability-dependent liability, hearer moves or a fit to data (`BLUEPRINT.md` §4).

## 2 One model, four theories

All theories share the world (p; consensus c; whether L already holds p), the lexicon, the RSA speaker and listener, and the response move, and each theory sets four switches differently (`THEORIES` in `commitment_model.py`):

| Theory | Shared CG | Accountability | Speaker inference | Speaker types |
|---|---|---|---|---|
| box (container) | yes | no | yes | no |
| mentalist | no | no | yes | yes |
| commitment (normative) | no | yes | no | yes |
| **inclusive** (commitment + mentalist) | no | yes | yes | yes |

- **Shared CG.** In the container view the common ground is a single object that both interlocutors have access to, so the speaker knows whether p is already in it. Without this assumption each interlocutor has their own perspective, and the speaker's access to the hearer is a memory with some accuracy, or for a stranger only the community base rate.
- **Accountability.** On the normative view a commitment can be challenged, so its expected cost is P(content false) × P(the addressee can check it). A claim about the hearer's own mind is checked by introspection, with probability 1, and a claim about the world or the community with probability d < 1, whereas without accountability every content carries the same sincerity cost, P(content false).
- **Speaker inference.** The mentalist listener inverts the speaker over its beliefs, its source on the hearer and its type. The normative listener takes commitments at face value with a default trust ρ.

**Lexicon** (commitment change potentials, Krifka 2015; no truth conditions of their own):

| Utterance | Commitments proposed |
|---|---|
| null | none |
| bare p | C_SL(p) |
| *ja* p | C_SL(p), C_SL(L holds p) |
| *bekanntlich* p | C_SL(p), C_SL(p is generally accepted) |
| *viele glauben, dass* p | C_SL(p is generally accepted); p only implicated |

**Speaker.** The speaker is informative about its belief over three cells: ¬p; p but L lacks p; p and L holds p. Managing common ground thus includes conveying whether p is already shared, and the speaker also pursues a goal of making L believe p and pays for the liability of its commitments.

**Normative layer.** An immutable `Record` keeps proposed, accepted and rejected commitments; accepted commitments are mutual and therefore common ground. The hearer's response (accept, "Nein", "Woher soll ich das wissen?") follows the same liability principle as the speaker's choice.

**Dynamics.** Speaker proposes, hearer infers and responds, record updates, and the speaker updates its model of the hearer from the response.

## 3 Typical use cases

| ID | Use case | Status |
|---|---|---|
| D2 | *ja* persuades more than bare for a hearer who did not know p | observed: Thoma et al. 2023 |
| D1a | *ja* > *bekanntlich* on adoption for such a hearer | observed: own comprehension data |
| H5 | *ja* preferred over bare when the speaker takes p to be shared | observed: Kaufmann & Kaufmann 2012 |
| H1 | *ja* avoided after the hearer asked whether p | observed: Zimmermann 2011 |
| H3 | *ja* draws "Woher soll ich das wissen?" from a hearer-new listener; *bekanntlich* is accepted | observed for *ja* (Döring 2016); the *bekanntlich* part is new |
| H8r | under high controversy a goal-driven speaker prefers *bekanntlich* to *ja* | observed: own production data (residual of Q1 in `../RESEARCH_LOG.md`) |
| D4 | an implicature conveys p, yet its speaker is blamed less than a sayer or presupposer once p turns out false | observed: Mazzarella et al. 2018 |
| P1 | *ja* raises inferred consensus from a stranger but not from a speaker who knows the hearer | new prediction |
| P3 | for a hearer-new listener, a stranger's *ja* lowers trust more than *bekanntlich* | new prediction |
| P4 | the speaker learns from the hearer's response whether p was already shared | new prediction |

## 4 Why the architecture is needed

**Coverage of parameter space.** The four theories were evaluated on the same 400 random parameter draws (`results/coverage/summary.csv`), and each cell gives the share of draws in which the use case holds.

| | D2 | D1a | H5 | H1 | H3 | H8r | D4 | P1 | P3 | P4 | all observed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| box | 0 | 0 | .99 | 1 | 1 | .90 | 1 | 0 | 0 | 0 | 0 |
| mentalist | .85 | 1 | .32 | 1 | .88 | .90 | .72 | 1 | .07 | 1 | .18 |
| commitment | 0 | 0 | .32 | 1 | .75 | .99 | 1 | 0 | 0 | 0 | 0 |
| inclusive | .88 | .96 | .32 | 1 | .81 | .99 | .93 | 1 | .85 | 1 | .22 |

**What each layer solves.**

1. **Separate perspectives and speaker inference (the mentalist layer)** are needed for every inference from a marker to something the hearer did not know: informative *ja* (D2, D1a), accommodation that depends on the speaker's source (P1), and the speaker learning from a response (P4).
   - Box fails these because a shared common ground leaves nothing to infer. If the listener is made uncertain about the common ground, as in Qing et al. (2016), the common ground is no longer shared, and the model has already moved to the mentalist view.
   - Commitment alone fails them because it draws no inference from the choice of commitment.
2. **Accountability (the commitment layer)** distinguishes contents by who can check them.
   - It makes *ja*, whose second commitment the hearer checks by introspection, riskier than *bekanntlich*, whose consensus claim the hearer cannot check. This yields the preference for *bekanntlich* under controversy (H8r: .99 vs .90) and the trust asymmetry (P3: .85 vs .07).
   - It is also the only principled way to separate persuasion from accountability (D4). In a belief-only model, blame can only track how strongly the speaker appeared to believe p, and that same inference drives persuasion. With a lenient sign test the mentalist variant still passes D4 in 72% of draws, against 93% for inclusive, so the next step is a quantitative version of D4.
3. **Commitment + mentalist (inclusive)** is the only variant that covers both groups. It has the widest coverage (on average 8.7 of 10 use cases, against 7.7 for mentalist, 4.9 for box and 4.1 for commitment) and the largest region in which all use cases hold (.19, against .03 for mentalist).

**Capabilities that are structural rather than parametric.** Only theories with a record can state the following, whatever the parameters:

- A liar is committed to p without believing it, which is how lying with presuppositions works (Viebahn 2020).
- A hearer who accepted p can be held to it later ("Du hast doch zugestimmt") even if she privately doubts p.
- Mutuality needs no infinite stack of beliefs: by the Acceptance principle an accepted commitment is common ground, while the belief hierarchy that RSA computes stays bounded.

**Limitations.**

- On the observed use cases alone, inclusive improves on mentalist only modestly (joint coverage .22 vs .18), since most of the gain over box comes from the mentalist layer. The commitment layer shows its strength on new predictions (P3) and on the structural capabilities, so the next experiment has to test those.
- H5 holds in only 32% of draws for every perspective theory. It needs a speaker who is confident that the hearer already holds p: the rank correlation with memory accuracy is +.62. This is the strong use condition of *ja* and is plausible, but H5 should be tested with a speaker who has certain knowledge, such as an answer to the hearer's own earlier claim.
- *viele glauben* currently reads as distancing: for a hearer-new listener it lowers belief in p, to .27. The implicature that the speaker believes p needs a speaker who is expected to state its own view.

## 5 Purpose of the model at each stage

**Prototype stage (now): coverage.** The question is how much of parameter space produces each use case under each theory, as in §4. A theory is better here when it covers more use cases, in a larger joint region, with fewer stipulated parts, and this stage uses no human data beyond the qualitative patterns.

**Theory stage: model comparison against human data.** Each theory in §2 is a separate generative model with the same parameters, apart from those its switches remove. Comparison proceeds by fitting each theory to participant-level data and comparing held-out predictive performance (leave-one-participant-out ELPD with the participant kept intact, as in the RSA discovery protocol).

- **Existing data.** Comprehension: 80 participants, 640 critical trials of goal and adoption ratings by marker × pragmatic controversy × implied goal; production has 80 participants choosing among three markers by controversy × goal. Fitting them requires *soviel ich weiß* in the lexicon, as a weaker commitment, and a link from ratings to model quantities (adoption ↔ P(p), goal ↔ P(strategic)). Because neither dataset manipulates what the hearer knows or the speaker's source, the four theories will differ there mainly in the H8r pattern, so these data alone cannot decide between the theories.
- **Discriminating experiment.** Cross marker (null, bare, *ja*, *bekanntlich*) with hearer knowledge (new vs known p) and speaker source (stranger vs a speaker who knows what the hearer read). Measure belief, perceived consensus and trust, and add a response choice (accept / "Nein" / "Woher soll ich das wissen?") and a falsification follow-up measuring blame. P1 separates box from the perspective theories; P3, the response choice and blame separate mentalist from inclusive.

## 6 Results on the existing data (2026-11-23)

**Fit (C9).** All four theories were fitted to the comprehension ratings and the production choices with *soviel ich weiß* added, and scored by 5-fold cross-validation with participants kept intact (held-out log likelihood, higher is better; `results/fit_existing/cv_summary.csv`).

| Model | Adoption | Goal | Production | Total |
|---|---|---|---|---|
| mentalist | 7.3 | 186.1 | −682.0 | −488.7 |
| inclusive | 7.1 | 185.5 | −683.0 | −490.4 |
| box | 6.8 | 165.9 | −683.5 | −510.9 |
| commitment | 6.4 | 165.9 | −683.7 | −511.5 |
| cell means | −9.7 | 169.2 | −683.0 | −523.6 |
| intercept | −13.8 | 157.7 | −685.1 | −541.2 |

- **Speaker inference is needed.** The theories with it beat box and commitment by about 21 points, in 4 of 5 folds (5 of 5 for mentalist), almost entirely on the goal ratings.
- **Accountability is not identified** by these data: mentalist and inclusive differ by 1.6 points, within optimisation noise.
- **Production is not explained** by any theory beyond the marker base rates.
- **Pathologies.** The fitted parameters show weak pragmatic reasoning (α ≈ 0.75 to 1.1 for the inference theories) and several values at their bounds: default trust 0.5, and almost all speakers having weak evidence. 29 of 48 optimisations stopped at the iteration limit.

**Design analysis (C10).** Data were simulated from each theory's fit and scored under every theory without refitting (`results/design_analysis/`).

- The existing design separates box and commitment from the rest but not inclusive from mentalist (recovery .5 to .6).
- In a new design (marker × hearer knowledge × speaker source), adoption and goal ratings still do not separate them (.51 with 80 participants).
- The response choice does (.99 with 80, .89 with 20), and so does blame after p is revealed false (1.00).
- The blame contrast follows from the structure of the theories: under accountability, bare, *ja* and *bekanntlich* are blamed alike and *soviel ich weiß* much less, because a hedge commits to belief, not to p, whereas under the mentalist theory blame is flat across markers.
- The response contrast partly reflects parameters that the existing data never constrained.

**Two community levels (C12).** Separating local consensus (pc_prag) from public acceptance (norming) lowers the held-out fit by 8 to 9 points, and under it weak and strong *ja* are indistinguishable (±0.7). This is provisional: most optimisations stopped at the iteration limit, and the two-level model does not nest the single-level one.

## 7 Next steps

1. Rerun the fits with more iterations, or with gradients (JAX), until all optimisations converge, and add participant random effects.
2. Design the next experiment around the response choice and blame after falsification, with *soviel ich weiß* as the hedge contrast and the null and bare baselines.
3. Replace the sign test for D4 with the ratio of blame to persuasion that Mazzarella et al. (2018) report.
4. Read Lee and Pinker (2010) and the 2025 *Linguistics and Philosophy* paper on commitments through library access, and cite Asher and Lascarides (2013) as the main precursor (see `BLUEPRINT.md` §4).
