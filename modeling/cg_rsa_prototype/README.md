# CG-RSA toy prototypes: ja vs bekanntlich

Qualitative prototypes of a common-ground-management RSA model of German consensus markers. They check whether predictions P1–P5 from `reports/共识标记 CG RSA 发表路线.md` keep their sign across parameter space before anything is preregistered.

| Version | Files | Architecture |
|---|---|---|
| **Framework v2 (current; see `modeling/framework_design.md` and `modeling/RESEARCH_LOG.md`)** | `landscape_model.py`, `phenomena.py`, `run_protocol.py`, `run_q1_production.py`, `run_n4.py`, `run_ablation.py`, `plot_protocol.R`, `results/protocol/`, `results/q1/`, `results/ablation/`, `results/readings/` | Epistemic-landscape semantics, lexical uncertainty over ja; development / held-out protocol |
| Principled model (predecessor of v1) | `principled_model.py`, `test_principled_model.py`, `run_principled_sweep.py`, `results/principled/` | Four RSA principles; no layer statuses, thresholds or leak; theoretical assumptions as model variants compared against published patterns |
| Unified model (pipeline; kept as contrast) | `unified_model.py`, `test_unified_model.py`, `run_unified_sweep.py`, `plot_unified.R`, `results/unified/` | One Anderson-style model for generic backgrounded content and for ja/bekanntlich; resource-rational scrutiny; checked against published patterns |
| Backdoor vs vigilance (exploratory) | `vigilance_model.py`, `test_vigilance_model.py`, `run_vigilance_sweep.py`, `plot_vigilance_sweep.R`, `results/vigilance/` | Three-parameter listener from `reports/背景化共识与认知警觉.md`: layered scrutiny ω, challenge cost c, leak λ from CG acceptance into belief |
| **Candidate 1 (current focus)** | `cg_update_model.py`, `test_cg_update_model.py`, `run_cg_update_sweep.py`, `plot_cg_update_sweep.R`, `results/cg_update/` | CG as a distribution (Anderson 2021), markers as CG updates; S&T's research strategy (graded prior and QUD effects that a categorical analysis cannot derive) |
| v1 | `st_model.py`, `test_st_model.py`, `run_st_sweep.py`, `plot_st_sweep.R`, `results/st/` | Scontras & Tonhauser (2025), with consensus markers as the test ground; Anderson (2021) CG-vs-belief update routes |
| v0 | `cg_rsa.py`, `test_cg_rsa.py`, `run_sweep.py`, `plot_sweep.R`, `results/` | Anderson (2021) alignment utility, argumentative goal weight, strategic speakers |

## Principled model: four RSA principles, assumptions compared as variants

The unified model below reproduced published patterns, but through stipulated machinery: layer statuses, scrutiny thresholds, a challenge stage and a leak rate. The principled model keeps only standard RSA ingredients.

1. **Standard RSA.** Speakers choose utterances for informativeness about the world (p, and how widely p is accepted) plus a goal weight β on belief in p. The listener inverts the speaker.
2. **Truth-conditional meanings about who accepts p.** There is no at-issue / not-at-issue machinery.
   - bare: p.
   - ja, weak lexicon: p ∧ c ≥ θ_weak. Strong lexicon: p ∧ the hearer knows p. The listener has lexical uncertainty over the two (Bergen, Levy & Goodman 2016).
   - bekanntlich: p ∧ c ≥ θ_bek.
   - "many believe p": c ≥ θ_many, so p is only implicated.
   - Presupposition triggers share ja's "taken as shared" content.
3. **The listener is a member of the community.** Whether she already knew p is a sample, h ~ Bern(c).
4. **Testimony is fallible.**
   - At the literal level, each conjunct is accepted with credence ρ₀, so a consensus claim is evidence over and above "p". ρ₀ = 1 is classical hard semantics.
   - At the pragmatic level, speakers are honest (and may be mistaken) or deceptive.

**Variants:**
- `full`;
- `no_self_sampling` (principle 3 off);
- `no_reliability` (all speakers honest, principle 4 off at L1);
- `ja_weak_only`, `ja_strong_only` (ja's lexicon fixed);
- each crossed with ρ₀ ∈ {1, .8, .5}.

There are 15 nuisance parameters and 300 paired draws (`results/principled/comparison.csv`).

| Assumption | Necessary for | Share of draws reproducing the pattern |
|---|---|---|
| Self-sampling (3) | crossover: knowers bek ≥ ja, non-knowers ja > bek | 31–42% with, 0% without |
| Reliability inference (4) | T3 Giunta (detection gap shrinks for unreliable sources) | 45–73% with, 0% without |
| Weak "taken as shared" semantics | T1 Thoma (accommodation advantage) and T2 Mazzarella | T1: weak 51–53%, strong 1–4%; T2: weak 59–75%, strong 16–27% |
| Fallible literal testimony (ρ₀ < 1) | T4 own data (equal inferred goal for ja and bek) | full model: 10% at ρ₀ = 1, 40% at .8, 69% at .5 |

- **Derived in every variant:** ja > bek on adoption for a hearer who did not know p (median +0.05 to +0.15).
- **Joint reproduction is limited:**
  - T1–T4 together hold in at most 19% of draws (weak ja, ρ₀ = .5); the full model with lexical uncertainty reaches 4%.
  - Joint success depends mainly on interpretable world parameters (rank correlations with the share holding):
    - how widely accepted p plausibly is (`consensus_mean`, +0.44);
    - how rational the speaker is (α, −0.28);
    - whether the speaker herself can be wrong (`speaker_error`, +0.14).
  - Thoma's advantage depends mainly on the consensus prior (+0.59) and on speaker error (+0.37). Its conditions are therefore that p is plausibly established and that the speaker is fallible.
- **Not derived in most of parameter space:** the strong-lexicon variant fails T1; the crossover is not robust (at most about 42%).

## Unified model: backgrounding, vigilance and consensus markers (pipeline; superseded as the main model)

**Encodings as layer bundles.**
- **Statuses.** At-issue content is *proposed*; not-at-issue content is *imposed* (AnderBois, Brasoveanu & Henderson 2015). On top of the content, an encoding can carry a claim about its CG status.
- **The bundles:**
  - bare: q at-issue;
  - presup: q not-at-issue, plus "q is already shared";
  - ja: q at-issue, plus not-at-issue "q is already shared";
  - bek: q ∧ community knowledge, at-issue;
  - implicate: q only suggested;
  - null: nothing.
- **Coverage.** Generic presupposition (as in the Thoma, Giunta and Mazzarella paradigms) and the consensus markers are therefore cases of one model.

**Speaker.**
- An informative speaker respects the truth of q equally in at-issue and not-at-issue layers. This is on-record commitment, as required by Mazzarella et al. 2018. CG-status claims are soft felicity conditions.
- A persuasive speaker may state a false q.

**Listener** (Anderson 2021):
1. **Scrutiny is resource-rational.** A layer is checked with probability ω_status = σ(γ(P(persuasive) − θ_status)). The backdoor/vigilance contrast becomes a single parameter, the threshold gap θ_NAI − θ_AI.
2. **Inference.** Unchecked content is accepted literally (tempered L1).
3. **Challenge.** Content is challenged probabilistically, and challenging not-at-issue content costs more.
4. **Belief.** Belief moves towards the CG at Anderson's learning rate λ_leak.

**Targets, with acceptance criteria fixed before simulation (`unified_model.targets_met`):**

| Target | Source | Criterion |
|---|---|---|
| T1 | Thoma, Becker & Kißler 2023 | presupposition more persuasive than assertion when q is new, and more so than in a supporting context |
| T2 | Mazzarella et al. 2018 | after falsification, presupposer and asserter equally trusted (within .10); implicator trusted more |
| T3 | Giunta et al. 2024/2025 | not-at-issue falsehoods detected less; the gap shrinks for an unreliable source |
| T4 | own data | ja ≈ bek on inferred goal (within .05), ja > bek on adoption |

**Calibration against our own data.**
- **Fitting.** For each of 1000 random nuisance draws, the threshold gap was solved so that ja and bek yield exactly equal inferred goal. This fits one parameter to one observation, in the spirit of Scontras & Tonhauser's qualitative checks.
- **Outputs.** `results/unified/calibrated_summary.csv` and `fig_unified_calibration.png`.

| Quantity | Result |
|---|---|
| draws with an equal-goal solution | 62% |
| calibrated θ_NAI − θ_AI | median 0.41, positive in 95% |
| implied scrutiny | at-issue ω ≈ .99; not-at-issue ω ≈ .76 |
| T3 (detection gap, shrinking for unreliable sources) | 95% |
| adoption ja > bek, never fitted | 100%; median 4.7–6.2 points (observed: 5.8 [0.9, 10.9]) |
| T1 Thoma | 17% (λ_leak = 0) → 39% (.5) → 78% (1) |
| T2 Mazzarella | 79%, independent of regime (it constrains the model's commitment assumption) |
| all four at once | 12% (λ_leak = 0) → 59% (λ_leak = 1) |

**Regime corners** at default nuisance parameters (`regime_corners.csv`):
- **vigilance** (θ gap 0, λ_leak 0) fails T1, T3 and T4: presupposition is less persuasive, there is no detection gap, and ja's inferred goal is too high.
- **pure backdoor** passes T1–T3 but fails T4, because ja's inferred goal is too low.

**Reading.**
- **The patterns jointly locate listeners in a "partial backdoor" region.** Backgrounded content is still reasoned about (ω_NAI ≈ .76, not 0), so ja reveals the speaker's goal as much as bekanntlich does. But it is checked less than at-issue content, and accepted common ground leaks into belief.
- **Each pattern constrains a different parameter.**
  - Our equal-goal finding forces a positive threshold gap, which also yields Giunta's detection gap.
  - Thoma's accommodation pattern requires λ_leak > 0.
  - Mazzarella constrains the commitment assumption, not the regime.
- **The ja > bek adoption gap is a consequence, not a fit.**
  - Its sign follows once the gap is positive.
  - Its predicted size (about 5–6 points) matches the observed 5.8 without being fitted.
  - Note that this size depends on reading belief as adoption on the same 0–100 scale.

**Caveats.**
- Bekanntlich is treated as at-issue throughout, which is still a hypothesis.
- T2's implicature component is built in through the absence of a literal layer.
- About 38% of nuisance draws have no equal-goal solution in the scanned range.

## Backdoor vs epistemic vigilance as parameter regimes (exploratory, superseded)

**Question.** Does presenting content as common ground let it bypass epistemic vigilance? The positions are taken from `reports/背景化共识与认知警觉.md`.

**Latent state** z = (g, p, h, s, ψ):
- g: p is community knowledge;
- p: p is true;
- h: the hearer already knows p;
- s: the speaker assumes the hearer knows p;
- ψ: the speaker is informative or persuasive (Fang et al. 2026).

**Utterances** and their content layers:

| Utterance | At-issue | Not-at-issue |
|---|---|---|
| bare | p | p is hearer-new |
| ja | p | p is already shared |
| bekanntlich | p ∧ g (default) | — (or g, when `bek_layer="nai"`) |
| null | — | — |

**Speakers.**
- Informative speakers respect at-issue truth (hard) and not-at-issue felicity (soft).
- Persuasive speakers maximise the literal listener's credence in p, lie at-issue with weight `lie_weight`, and ignore felicity.

**Listener, in three stages.**
1. **Layered interpretation:** P(z | u) ∝ P(z) · S1(u | z)^ω_u · ∏ Lit_ℓ^(1−ω_ℓ). ω_u is the scrutiny of the layer that carries u's distinctive content, so ja → ω_NAI, while bare and bekanntlich → ω_AI.
2. **Probabilistic Table:** P(challenge_ℓ) = σ(λ_c(conflict_ℓ − c_ℓ)), with c_NAI > c_AI under both positions. An unchallenged at-issue p enters CG_L.
3. **Belief and adoption:** B = B_vig + λ_leak · (CG_L(p) − B_vig).

**Regimes.**
- **backdoor:** ω_NAI ∈ [0, .2], ω_AI ∈ [.8, 1], λ_leak ∈ [.3, 1].
- **vigilance:** ω_NAI = ω_AI ∈ [.8, 1], λ_leak ∈ [0, .05].

The 22 nuisance parameters are sampled; each draw is evaluated under both regimes (paired, 3000 draws).

Results (`results/vigilance/regime_summary.csv`; bekanntlich at-issue; effects on a 0–100 scale; the hearer did not know p unless stated):

| Prediction | backdoor | vigilance | backdoor > vigilance (paired) |
|---|---|---|---|
| D1 belief ja − bare | positive in 93%, median +1.0 | negative in 90%, median −2.3 | 98% |
| Trust ja − bare | ≈ 0 (median −1.0) | negative in 95%, median −18.7 | 95% |
| D2 change in ja − bek gap, advocate − neutral | positive in 99.6%, median +11.7 | positive in 90%, median +3.3 | 95% |
| D3 CG acceptance − belief after ja | median +3.8 | median +16.5 | 0.6% (vigilance larger) |
| D4 challenge of the CG claim, ja − bek | median +30.8 | median +30.5 | 50% (no difference) |
| Belief ja − bek, neutral speaker | positive in 99.8%, median +4.0 | positive in 70%, median +1.2 | 88% |

Findings:

1. **D1 and trust give opposite signs in the two regimes.**
   - D1 is the report's cleanest test, and its signs hold in about 90% of nuisance draws in each regime.
   - D1 is small (about 1–4 points). Trust after ja vs bare for a hearer-new p is much larger: about −19 points under vigilance and about 0 under backdoor. It is the stronger discriminator.
2. **The two backdoor components are separately identifiable** (`results/vigilance/plane.csv`).
   - The sign of D1 is set entirely by ω_NAI: it flips near ω_NAI ≈ 0.8, and λ_leak only scales its size.
   - D3 is set almost entirely by λ_leak: it falls linearly from about 13–17 points at λ_leak = 0 to 0 at λ_leak = 1, and depends little on ω_NAI.
   - So the report's fallback of merging them into one "backdoor index" is unnecessary if D1 or trust is measured together with D3.
3. **Correction to the report: D2 does not reverse sign under vigilance.**
   - The gap grows when the speaker is an advocate under both regimes, because bekanntlich's at-issue claim is discounted under both. Backdoor predicts a larger change (paired 95%).
   - D2 therefore discriminates only by size. With not-at-issue bekanntlich, D2 is about 0 in both regimes.
4. **D4 (challenge) does not separate the regimes.** It diagnoses bekanntlich's layer: the ja − bek difference is about 31 points with at-issue bekanntlich and 57–77 with not-at-issue bekanntlich. This fits the report's point that both camps accept claim C2.
5. **The observed ja > bek adoption gap at a neutral speaker arises more reliably under backdoor** (99.8% vs 70%), and only when bekanntlich is at-issue. With not-at-issue bekanntlich it disappears in both regimes.

Figures: `results/vigilance/fig_vigilance_regimes.png` and `results/vigilance/fig_vigilance_plane.png`.

## Candidate 1: graded, prior- and QUD-sensitive CG inferences from ja

**Strategy.** This follows Scontras & Tonhauser (2025). They showed that projection from *know* is graded and modulated by the prior and the QUD, which a lexical presupposition does not predict but RSA derives. The analogue here concerns the categorical analysis of ja (Gutzmann, Döring), on which ja presupposes that p is in the CG. That analysis predicts an all-or-nothing CG inference: "the speaker assumes the hearer knows p" should sit at ceiling whatever the prior or QUD.

**Model.** The CG is a distribution (Anderson 2021), and markers are functions that update it.
- The speaker's CG copy c = P_S(p already shared).
- L0 takes the speaker's assumed CG as its prior.
- The marker updates:
  - **bare**: condition on p, and on s = 0 (p is presented as new);
  - **ja**: condition on p, and on s = 1 (p is presented as already shared);
  - **bekanntlich**: condition on p and on community knowledge g = 1, leaving the dyadic status s alone;
  - **null**: no update.
- The speaker maximises E_{s~c}[log L0(QUD answer, s | u)] − cost. This is Anderson's alignment objective restricted to the QUD.

Neither the prior nor the QUD appears in any marker meaning.

**Design simulated.** Prior (p rarely vs widely known) × QUD (p? vs A?) × utterance (null, bare, ja, bekanntlich). The dependent variables mirror S&T:
- naturalness, P(u | condition);
- "speaker assumes hearer knows p", E_L1[c];
- "speaker takes p to be widely known", P_L1(g = 1).

**Robustness.** From `results/cg_update/sweep_summary.csv`, 3000 random parameter draws:

| Prediction | Holds | Median effect |
|---|---|---|
| G1 the prior raises the CG inference after ja | 100% | +0.15 |
| G1 … and the CG inference after ja stays below ceiling (< .9) under the low prior | 77% | ja's CG inference is .61 |
| G5 anti-presupposition: bare lowers the CG inference below null | 99.4% | +0.28 |
| G5 … more strongly when p is widely known | 77% | +0.08 |
| G6 community inference bek > ja | 100% | +0.31 |
| G2 ja is more natural when p is a reason (A?) than an answer (p?) | 88% | about ×1.5 on the log-ratio scale; small in absolute terms |
| G4 the CG inference after ja is higher under A? than p? | 86% | +0.01 |
| G3 the QUD penalty is larger for ja than for bek | 62% | depends on ε and α |
| G6 dyadic CG inference ja > bek | 52% | depends on ε and α |

**Reading.**
- **Robust, S&T-style predictions:** G1, G5 and G6-community.
  - G1: the CG inference from ja is graded and prior-sensitive, against the categorical prediction of a ceiling.
  - G5: the bare form triggers an anti-presupposition ("the speaker thinks you don't know p"), graded by the prior. This is a Maximize-Presupposition-style competition effect derived from ja–bare competition.
  - G6-community: the community inference separates bekanntlich from ja.
- **QUD effects have the right sign but are small.** They come mostly from the general redundancy of mentioning p under p?, not from a ja-specific penalty.
- **G3 and G6-dyadic depend on ε**, the softness of the CG-status update. With sharp updates (ε → 0, close to a categorical presupposition) and high α, both hold. These are therefore not robust predictions, but data on them would estimate how categorical ja's CG update is.
- **The flat bekanntlich line in the CG-inference panel** of `fig_cg_update_predictions.png` is partly structural. bekanntlich fixes g = 1, and the prior manipulation only changes P(g), not c | g.

Figures: `results/cg_update/fig_cg_update_predictions.png` shows the default-parameter pattern for the design; there are also `fig_cg_update_robustness.png` and `fig_cg_update_one_d.png`.

## Run

```bash
cd modeling/cg_rsa_prototype
uv run --with-requirements requirements.txt python -m pytest -q
uv run --with-requirements requirements.txt python run_st_sweep.py   # v1, about 15 s
Rscript plot_st_sweep.R
uv run --with-requirements requirements.txt python run_sweep.py      # v0
Rscript plot_sweep.R
```

## v1: consensus markers as a test ground for Scontras & Tonhauser (2025)

The architecture follows the WebPPL back-off model of Scontras & Tonhauser (2025, SuB 29; `models/2-backoff-to-prior/model.wppl` in github.com/judith-tonhauser/SuB29-Scontras-Tonhauser). Their *know* model infers projection of the complement C from an utterance whose truth conditions entail C. Consensus markers instead have conventional content *about* the common ground. That makes them a direct test of the architecture: does reasoning about the speaker's private assumptions A, when applied to expressions that talk about A, yield the observed comprehension pattern?

| Scontras & Tonhauser 2025 | v1 |
|---|---|
| Worlds ⟨BEL, CC⟩ | worlds ⟨p, kg, kh, act⟩: p true, p is community knowledge, hearer knows p, recommended action is good; knowledge is factive |
| 9 observation-based speaker assumption sets A with hand-set weights (`testCommitment2`) | 5 sets: none, p, p + hearer knows (dyad), p + community knows, both; weights swept |
| `condition(state in cg)` | soft veridicality: the speaker never takes a false p for granted, but may misjudge hearer or community knowledge |
| L0 uniform over A ∩ ⟦u⟧, returns QUD answer | L0 uses the world prior over A ∩ ⟦u⟧, because p must support act. Under null, CG content is linked to act only with probability `salience_null` (Table model: p must be put on the table) |
| S1: truthful, ∝ exp(α(log L0(Q(w)) − cost)) | same, plus not-at-issue use conditions on A |
| QUD given (BEL? vs CC?) | QUD inferred (Kao et al. 2014): p? vs act?; inferred goal strength = P(QUD = act?) |
| L1(w, A \| u, Q) | L1(w, A, Q \| u, context) |
| Response = PL with prob exp(−KL(PL ‖ prior)/3), else prior | the same back-off, applied as an update route: only **scrutinised** content enters the KL |

Marker meanings:

| Utterance | At-issue (truth conditions) | Not-at-issue (use condition on A) |
|---|---|---|
| null | ⊤ (only "Du solltest A.") | — |
| bare p | p | A does not include kh (soft, `eps_bare`) |
| ja p | p | strong: A includes kh; weak: A includes kh or kg |
| bekanntlich p | p ∧ kg (default) | ablation `bek_at_issue=False`: kg moves to a use condition on A, and the truth conditions are p only |

Update routes, after Anderson (2021), who separates CG update from private belief:

- **marker-specific** (default): only at-issue content is scrutinised before it updates private belief and adoption, i.e. p for bare and ja, and p and kg for bekanntlich. Not-at-issue content is accommodated.
- **uniform** (control): p and kg are scrutinised for every marker.

Adoption is exp(−KL/τ)·P_L1(act) + (1 − exp(−KL/τ))·P_prior(act), the expected value of S&T's response generator.

Contexts follow Design A of the CogSci plan:

- **shared**: speaker and hearer read p together, so kh = 1 and A includes kh.
- **new**: the hearer has never heard of p (kh = 0); A is latent.

### v1 results

Source: `results/st/sweep_summary.csv` and `results/st/sweep_route_effect.csv`. There are 3000 random draws per ja semantics. Each draw is evaluated under both routes and both bekanntlich statuses, so all comparisons below are paired. The **equal_goal** region keeps draws in which ja and bekanntlich raise inferred goal equally in the new context (|difference| < 0.02), as observed in the comprehension experiment.

Shares of draws in which each prediction holds (marker-specific route; columns are ja semantics / bekanntlich status):

| Prediction | weak, at-issue | strong, at-issue | weak, use-cond. | strong, use-cond. |
|---|---|---|---|---|
| P1: any mention of shared p raises inferred goal over null | 100% | 100% | 100% | 100% |
| P1: ja ≈ bek on goal (shared) | 99% | 99% | 98% | 98% |
| P3: (ja/bek − bare) goal increment larger when p is new | 93% | 91% | 96% | 96% |
| P4: ja > bek on "speaker assumes hearer knows" and bek > ja on "speaker assumes community knows" | 10% | 51% | 100% | 100% |
| P5: adoption ja > bek (new) | 97% | 98% | 86% (median 0.000) | 62% (median 0.000) |
| P5: adoption gap larger when p is new than when shared | 96% | 97% | 32% | 33% |
| ja − bek adoption ≥ 5 points (new), equal_goal region | 41% | 42% | 0% | 0% |

Paired effects on the ja − bekanntlich adoption gap (new context, 0–1 scale):

| Contrast | weak ja | strong ja |
|---|---|---|
| marker-specific − uniform route | median 0.0015 (q95 0.023), positive in 100% | median 0.0003 (q95 0.011), positive in 100% |
| bek at-issue − use-conditional | median 0.054 (q95 0.17), positive in 97% | median 0.057 (q95 0.17), positive in 98% |

Findings:

1. **v1 reproduces the observed dissociation.** ja and bekanntlich give the same inferred goal, but bekanntlich is adopted less. The adoption gap is ≥ 5 points in about 40% of the draws where the two markers give equal goal; v0 managed this in 0.1%.
2. **The mechanism is the at-issue status of Known_G, not the routing per se.**
   - Moving bekanntlich's Known_G into a use condition removes the gap (median 0, ≥ 5 points in 0% of draws).
   - The marker-specific route always helps, but only by a tenth of a point at the median. ja's not-at-issue content moves the listener's beliefs about the world too little for its scrutiny to matter.
   - In S&T terms: an at-issue claim that p is common knowledge is far from the prior of a hearer who did not know p, so the response backs off to the prior.
3. **The back-off temperature τ sets the size of the gap.** It is about 10 points at τ ≈ 1 and 3 points at τ ≈ 8, while the goal difference stays at 0.02 (`results/st/sweep_1d.csv`, weak ja).
4. **New, testable interaction (P5).** The adoption gap should be larger when the hearer did not know p than when p was shared. This holds in 96–97% of draws under at-issue bekanntlich, and in only about 32% under the use-conditional ablation, which makes it the crucial experimental test of bekanntlich's at-issue status.
5. **P1 and P3 are sign-stable but small.** In the equal_goal region the median effects are 0.5–0.8 points.
6. **P4 is semantics-dependent and diagnoses bekanntlich's status.**
   - The crossover holds in 100% of draws when bekanntlich is use-conditional.
   - With at-issue bekanntlich, community knowledge is inferred about the *world* rather than about the speaker's assumptions, so the "speaker assumes community knows" question no longer separates the markers.
   - Hence, whether a "Geht Anna davon aus, dass p allgemein bekannt ist?" slider shows the crossover is itself evidence on the at-issue question.

## v0 (kept for comparison)

v0 extends Anderson (2021) differently:
- the speaker utility is −KL(speaker belief ‖ CG after u) plus an argumentative goal weight β;
- the speaker is either cooperative or strategic;
- adoption is a learning-rate update of belief in p.

Summary from `results/sweep_summary.csv`:
- **P1** holds exactly when mentioning p as a reason raises literal adoption.
- **P3** holds in 90–92% of draws in the empirically constrained region.
- **P5** trust reverses under strong ja.
- **The adoption dissociation cannot be produced** (≥ 5 points in 0.1% of the equal-goal region). This failure motivated v1.

## Limitations

- **Single turn only.** Anderson's multi-turn loop is not used.
- **Coarse latent space.** Assumption sets and worlds are small and binary, and the QUD set has only two members.
- **Hand-set sampling ranges.** Shares of parameter space depend on them.
- **L0 departs from S&T.** It uses the world prior rather than a uniform one, plus a salience link from p to act.
- **No fitting to data.** No stage is fitted yet; the predictions are qualitative.
- **soviel ich weiß and doch are not included.**
