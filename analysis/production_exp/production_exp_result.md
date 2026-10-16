# Production experiment results

## Where the Bayesian models are

### Confirmatory Bayesian ordinal models

Main analysis script:
- [analysis/production_exp/03_hierarchical_regression.R](analysis/production_exp/03_hierarchical_regression.R)

Saved fits:
- [analysis/production_exp/data/fit_brms_additive_3markers.rds](analysis/production_exp/data/fit_brms_additive_3markers.rds)
- [analysis/production_exp/data/fit_brms_full_3markers.rds](analysis/production_exp/data/fit_brms_full_3markers.rds)

### Confirmatory full Bayesian model

The main full Bayesian model is:

$\texttt{marker} \sim pc\_prop\_c * pc\_prag\_c * g\_c + (1 \mid submission\_id)$

implemented in [analysis/production_exp/03_hierarchical_regression.R](analysis/production_exp/03_hierarchical_regression.R).

Notes:
- family: cumulative probit
- outcome: ordinal marker choice with 3 levels
- coding:
  - higher `pc_prop_c` = higher propositional controversy
  - higher `pc_prag_c` = higher pragmatic controversy
  - higher `g_c` = stronger speaker goal

### Bayesian sensitivity model

Robustness script:
- [analysis/production_exp/06_sensitivity_random_slopes.R](analysis/production_exp/06_sensitivity_random_slopes.R)

Saved fit:
- [analysis/production_exp/data/fit_brms_sensitivity_topic_slopes.rds](analysis/production_exp/data/fit_brms_sensitivity_topic_slopes.rds)

Sensitivity model:

$\texttt{marker} \sim pc\_prop\_c * pc\_prag\_c * g\_c + (1 + pc\_prag\_c + g\_c \mid submission\_id) + (1 \mid topic)$

This is the stricter robustness model, but not the primary confirmatory model.

## Which model is used for which plot

- [analysis/production_exp/plots/fig17_empirical_vs_model_by_condition.png](analysis/production_exp/plots/fig17_empirical_vs_model_by_condition.png): empirical proportions plus posterior predictions from the best-fitting additive `brms` cumulative-probit model.
- [analysis/production_exp/plots/fig18_posteriors_and_thresholds.png](analysis/production_exp/plots/fig18_posteriors_and_thresholds.png):
  - top panel = coefficients from the primary full `brms` cumulative-probit model
  - bottom panel = thresholds `mu[1]` and `mu[2]` from the Bayesian noisy-threshold Stan model in [analysis/production_exp/02_bayesian_thresholds.R](analysis/production_exp/02_bayesian_thresholds.R)
- [analysis/production_exp/plots/fig11_rsa_soft_thresholds.png](analysis/production_exp/plots/fig11_rsa_soft_thresholds.png): soft thresholds from the separate RSA model in [analysis/production_exp/04_rsa_soft_thresholds.R](analysis/production_exp/04_rsa_soft_thresholds.R)

So the paper figures currently combine two model families:
- cumulative-probit ordinal models (`brms`) for regression effects and posterior predictions
- noisy-threshold model (Stan) for the threshold plot in Fig. 18

The RSA model is a separate complementary analysis. It is not the source of the Fig. 18 threshold panel.

## How thresholds are inferred

There are two different threshold analyses in this project.

### 1. Noisy-threshold cumulative-probit model

This is the threshold model used for the threshold panel in Fig. 18.

Code:
- [analysis/production_exp/02_bayesian_thresholds.R](analysis/production_exp/02_bayesian_thresholds.R)
- [analysis/production_exp/models/noisy_threshold.stan](analysis/production_exp/models/noisy_threshold.stan)

Inference logic:

1. Each trial gets a latent score

$$
\eta_t = \beta_{pc\_prop} \, pc\_prop_t + \beta_{pc\_prag} \, pc\_prag_t + \beta_g \, g_t + u_{s(t)}
$$

2. Two ordered thresholds `mu[1] < mu[2]` divide that latent scale into three marker regions.
3. Base cumulative-probit probabilities are computed from those thresholds.
4. Marker-specific costs downweight `ja` and `bekanntlich`.
5. Stan infers the posterior over thresholds, coefficients, costs, and participant intercepts jointly from the observed marker choices.

Interpretation:
- values below the first threshold favor `soviel ich weiß`
- values between the thresholds favor `ja`
- values above the second threshold favor `bekanntlich`

These thresholds are therefore inferred as part of an ordinal latent-variable model, not by fitting the RSA utility directly.

### 2. RSA soft-threshold model

This is the separate RSA analysis.

Code:
- [analysis/production_exp/04_rsa_soft_thresholds.R](analysis/production_exp/04_rsa_soft_thresholds.R)

Inference logic:

1. Construct perceived controversy as

$$
PC = pc_{prop} \times pc_{prag}
$$

2. Construct utility as

$$
U(pc, g) = -w_{pc} \, pc + w_g \, g - w_{int} \, pcg
$$

3. Place soft intervals on the utility axis, with Gaussian threshold noise and marker costs.
4. Fit the resulting choice probabilities directly to observed production choices.

Interpretation:
- this model gives a more explicitly RSA-style account of how markers partition the utility landscape
- these are the thresholds shown in Fig. 11, not the thresholds shown in Fig. 18

## Main Bayesian statistics

### Additive model

Model:

$\texttt{marker} \sim pc\_prop\_c + pc\_prag\_c + g\_c + (1 \mid submission\_id)$

Key estimates:
- `pc_prop_c = -0.11`, 95% CrI [$-0.21$, $-0.02$]
- `pc_prag_c = -0.09`, 95% CrI [$-0.27$, $0.09$]
- `g_c = 0.24`, 95% CrI [$0.07$, $0.42$]

Interpretation:
- higher propositional controversy predicts weaker markers
- higher goal strength predicts stronger markers
- pragmatic controversy trends negative, but the main effect is uncertain

### Full model

Key fixed effects from [analysis/production_exp/data/fit_brms_full_3markers.rds](analysis/production_exp/data/fit_brms_full_3markers.rds):
- `pc_prop_c = -0.113`, 95% CrI [$-0.208$, $-0.018$]
- `pc_prag_c = -0.089`, 95% CrI [$-0.265$, $0.088$]
- `g_c = 0.245`, 95% CrI [$0.078$, $0.421$]
- `pc_prop_c:pc_prag_c = -0.075`, 95% CrI [$-0.262$, $0.105$]
- `pc_prop_c:g_c = -0.004`, 95% CrI [$-0.197$, $0.184$]
- `pc_prag_c:g_c = -0.327`, 95% CrI [$-0.674$, $0.020$]
- `pc_prop_c:pc_prag_c:g_c = -0.173`, 95% CrI [$-0.537$, $0.185$]

Model comparison:
- additive vs. full: $\Delta \mathrm{ELPD}_{\text{full}} = -1.3 \pm 2.3$
- conclusion: the additive model remains preferable as the primary descriptive summary

## Posterior pairwise comparisons from the full Bayesian model

Script:
- [analysis/production_exp/07_bayesian_pairwise_full.R](analysis/production_exp/07_bayesian_pairwise_full.R)

Outputs:
- [analysis/production_exp/data/bayesian_full_pairwise_summary.csv](analysis/production_exp/data/bayesian_full_pairwise_summary.csv)
- [analysis/production_exp/data/bayesian_full_condition_predictions.csv](analysis/production_exp/data/bayesian_full_condition_predictions.csv)

Condition means on the expected marker-strength scale:
- low `pc_prag`, low `g`: 2.11
- low `pc_prag`, high `g`: 2.38
- high `pc_prag`, low `g`: 2.16
- high `pc_prag`, high `g`: 2.21

Key contrasts:
- `g` effect at low `pc_prag`: mean $= 0.276$, 95% CrI [$0.112$, $0.442$], $P(>0)=0.9996$
- `g` effect at high `pc_prag`: mean $= 0.057$, 95% CrI [$-0.110$, $0.230$], $P(>0)=0.742$
- H3 interaction contrast: mean $= -0.219$, 95% CrI [$-0.456$, $0.018$], $P(<0)=0.966$

Interpretation:
- when pragmatic controversy is low, stronger speaker goal clearly increases marker strength
- when pragmatic controversy is high, the goal effect is much smaller
- this is the preregistered attenuation pattern

## Sensitivity model statistics

From [analysis/production_exp/data/brms_sensitivity_summary.csv](analysis/production_exp/data/brms_sensitivity_summary.csv):
- `pc_prop_c = -0.120`, 95% CrI [$-0.354$, $0.127$], $P(<0)=0.859$
- `pc_prag_c = -0.101`, 95% CrI [$-0.303$, $0.101$], $P(<0)=0.842$
- `g_c = 0.271`, 95% CrI [$0.036$, $0.506$], $P(>0)=0.988$
- `pc_prag_c:g_c = -0.360`, 95% CrI [$-0.717$, $0.000$], $P(<0)=0.975$

Interpretation:
- the key interaction remains negative even under a stricter random-effects structure
- this makes the interaction more credible as a directional effect

## Frequentist cross-check

Script:
- [analysis/production_exp/05_frequentist_ordinal.R](analysis/production_exp/05_frequentist_ordinal.R)

Outputs:
- [analysis/production_exp/data/frequentist_ordinal_coef_additive.csv](analysis/production_exp/data/frequentist_ordinal_coef_additive.csv)
- [analysis/production_exp/data/frequentist_ordinal_coef_full.csv](analysis/production_exp/data/frequentist_ordinal_coef_full.csv)
- [analysis/production_exp/data/frequentist_ordinal_model_compare.csv](analysis/production_exp/data/frequentist_ordinal_model_compare.csv)

Additive CLMM:
- `pc_prop_c = -0.113`, $p = .018$
- `pc_prag_c = -0.087`, $p = .336$
- `g_c = 0.243`, $p = .007$

Full CLMM:
- `pc_prag_c:g_c = -0.335`, $p = .064$

Model comparison:
- additive AIC = 1359.2
- full AIC = 1362.3
- likelihood-ratio test: $p = .293$

## RSA / noisy-threshold results

Scripts:
- [analysis/production_exp/02_bayesian_thresholds.R](analysis/production_exp/02_bayesian_thresholds.R)
- [analysis/production_exp/04_rsa_soft_thresholds.R](analysis/production_exp/04_rsa_soft_thresholds.R)

Outputs:
- [analysis/production_exp/data/fit_threshold_3markers.rds](analysis/production_exp/data/fit_threshold_3markers.rds)
- [analysis/production_exp/data/rsa_soft_threshold_summary.csv](analysis/production_exp/data/rsa_soft_threshold_summary.csv)

RSA soft-threshold summary:
- `w_pc = 0.406`, 95% CI [$0.152$, $1.113$]
- `w_g = 0.247`, 95% CI [$0.121$, $0.501$]
- `w_int = 0.617`, 95% CI [$0.244$, $1.572$]
- `threshold_soviel = -1.278`, 95% CI [$-1.965$, $-0.618$]
- `threshold_ja = -0.503`, 95% CI [$-0.755$, $-0.049$]
- `threshold_bekanntlich = -0.002`, 95% CI [$-0.175$, $0.520$]
- `sigma = 0.410`, 95% CI [$0.190$, $0.902$]

Original in-sample interpretation (qualified by the 2026-10-16 follow-up below):
- thresholds are ordered
- boundaries are soft rather than hard
- stronger markers incur nonzero costs
- the fitted utility landscape is consistent with weakest-sufficient behavior

The follow-up qualifies these earlier statements: positive costs and threshold order are imposed by the parameterization; the noise parameter is scale-confounded; the lowest boundary remains weakly identified after simplification. These fitted properties alone do not establish the corresponding cognitive mechanisms.

## Topic-held-out simplification and parameter identification (2026-10-16)

Removing marker costs and shared threshold noise together preserves a small predictive advantage over the specified ordinal MAP baselines. The resulting seven-parameter model retains the utility interaction, but the production choices provide weak information about some parameter combinations, especially the lowest threshold.

### Leave-one-topic-out comparison

Each fold withheld all 80 critical choices from one topic and fitted on the 560 choices from the other seven topics. The eight folds cover the same 640 critical choices. Independent propositional norming values remained available for the held-out topic. All remaining model parameters were estimated within each training fold; the original priors, bounds, fixed `lambda = 6`, and 20 initialization vectors were retained. Both marker costs and `sigma` were fixed exactly to zero, and their coordinates and priors were removed. The utility interaction remained free. Finite-lambda boundary smoothing remains present when `sigma = 0`.

The ordinary cumulative-probit comparators used additive or full-interaction predictors, with Normal(0, 1.5) priors on slopes and ordered natural-scale thresholds. Propositional controversy was standardized using training topics only. All compared models were population-level fits without participant random effects. These follow-up MAP comparisons are separate from the primary Bayesian mixed-model analyses above.

| Model | Held-out log loss | Summed log predictive density | Brier score | Ranked probability score |
|---|---:|---:|---:|---:|
| Full utility-threshold model | 1.075551 | -688.3527 | 0.652446 | 0.425776 |
| No marker costs or threshold noise | 1.076919 | -689.2279 | 0.653427 | 0.426658 |
| Ordinal additive MAP | 1.080601 | -691.5846 | 0.655325 | 0.429208 |
| Ordinal interactions MAP | 1.081334 | -692.0536 | 0.655235 | 0.429267 |

Lower log loss, Brier score and ranked probability score indicate better prediction; higher log predictive density indicates better prediction. The simplified model improves average log loss over additive ordinal MAP by 0.003682 nats per response and over interaction ordinal MAP by 0.004415, with respective topic wins of 6/8 and 5/8. Its summed log-density gains are 2.36 and 2.83 nats. Relative to the full utility-threshold model, its log loss increases by 0.001368, corresponding to a total log-density loss of 0.88 nats; it improves prediction in 2/8 topics. The predictive differences are small.

Earlier single-component ablations gave log losses of 1.074296 without marker costs, 1.077721 without threshold noise, and 1.076841 without the utility interaction. These are conditional drop-one effects after refitting the remaining parameters. They do not provide an additive decomposition of the model's advantage over ordinal regression.

### Parameter identification

The full model's shared threshold-noise parameter is confounded with the common utility/threshold scale in the implemented likelihood. With `C = sqrt(pi/8)`, define

$$
a = \frac{1}{\sqrt{1+(\lambda\sigma C)^2}}.
$$

Setting `sigma = 0` and multiplying all utility weights and thresholds by `a` leaves the choice probabilities unchanged. A numerical check over 2121 perceived-controversy/goal settings gave a maximum probability discrepancy of $3.33\times10^{-16}$. Priors and hard parameter bounds can change MAP predictions under this transformation. Thus, the noise ablation's score difference cannot independently identify a psychological noise mechanism.

Fixing both `sigma = 0` and `lambda = 6` removes this scale ambiguity from the simplified model. Its seven-coordinate probability Jacobian has numerical rank seven in all training folds and at a prior-centered parameter vector on a broader hypothetical design. This supplies local evidence against an exact redundant direction at those points; global structural identification remains unestablished.

Practical identification remains weak. In coordinates standardized by prior SDs, the training-design Jacobian condition numbers range from $1.68\times10^4$ to $3.79\times10^4$. The smallest eigenvalues of the expected likelihood Fisher information range from $2.68\times10^{-6}$ to $1.29\times10^{-5}$; each fold has at least two directions below the unit curvature contributed by the independent Normal priors in these coordinates. These are likelihood-information diagnostics, rather than posterior Hessian estimates.

The weakest direction mainly changes the lowest threshold and its gap to the second threshold. Moving the lowest threshold down by 0.5 while holding the other physical thresholds and weights fixed changes any training-input choice probability by at most 0.000112. The corresponding changes in total training log likelihood range from -0.000453 to +0.002192, with all shifted parameter vectors inside the original bounds. This sensitivity check shows that the observed choices provide little information about the lowest boundary. Stable MAP estimates can therefore reflect prior and boundary constraints along weak directions.

### Interpretation and reproducibility

The simplified utility-threshold model retains a small descriptive topic-held-out advantage over the ordinary ordinal MAP baselines. Precise psychological interpretations of all seven parameters remain unsupported, especially for the lowest threshold. The positive cost parameterization, shared-noise estimate and in-sample threshold ordering in the original fit do not independently establish that costs or threshold noise are required by the data, or that speakers implement a weakest-sufficient algorithm.

This is retrospective validation of an author-requested simplification following earlier ablations. Model development had already used these topics, and the participants overlap across training and test topics. Scores use point-estimate predictive probabilities. The comparison therefore provides a diagnostic of the current model family within these materials; it does not establish a general model ranking or a cognitive mechanism.

All 160 simplified-model optimization starts converged. Fixed-zero components, disjoint topic folds, complete held-out coverage, probability normalization and numerical derivative stability were checked. The full and ordinal results were reused after verifying unchanged input fingerprints. No stochastic inference was rerun.

Evidence and reproduction:

- [Detailed results and limitations](/Users/heningwang/Documents/GitHub/Dissertation/subprojects/sub4-rsacm/drafts/goal-prediction-comparison/production_simplified_results.md)
- [Pooled comparison data](/Users/heningwang/Documents/GitHub/Dissertation/subprojects/sub4-rsacm/drafts/goal-prediction-comparison/production_simplified_comparison.csv)
- [Topic-paired differences](/Users/heningwang/Documents/GitHub/Dissertation/subprojects/sub4-rsacm/drafts/goal-prediction-comparison/production_simplified_paired_differences.csv)
- [Identification diagnostics](/Users/heningwang/Documents/GitHub/Dissertation/subprojects/sub4-rsacm/drafts/goal-prediction-comparison/production_simplified_identifiability.csv)
- [Lowest-threshold sensitivity](/Users/heningwang/Documents/GitHub/Dissertation/subprojects/sub4-rsacm/drafts/goal-prediction-comparison/production_simplified_theta1_sensitivity.csv)
- [Analysis specification](/Users/heningwang/Documents/GitHub/Dissertation/subprojects/sub4-rsacm/drafts/goal-prediction-comparison/production_simplified_specification.md)
- [Reproduction script](/Users/heningwang/Documents/GitHub/Dissertation/subprojects/sub4-rsacm/drafts/goal-prediction-comparison/production_simplified_loto.R)
- [Comparison figure](/Users/heningwang/Documents/GitHub/Dissertation/subprojects/sub4-rsacm/drafts/goal-prediction-comparison/production_simplified_comparison.pdf)

## Final write-up

We analyzed 640 critical trials from 80 participants using Bayesian cumulative-probit mixed models, frequentist cumulative-link mixed models, and a complementary noisy-threshold RSA analysis. In the primary Bayesian models, higher propositional controversy reliably predicted weaker marker choice, while stronger speaker goal predicted stronger marker choice. In the additive Bayesian model, `pc_prop_c = -0.11`, 95% CrI [$-0.21$, $-0.02$], and `g_c = 0.24`, 95% CrI [$0.07$, $0.42$], whereas the main effect of pragmatic controversy was negative but uncertain, `pc_prag_c = -0.09`, 95% CrI [$-0.27$, $0.09$]. In the full Bayesian model, the critical interaction between pragmatic controversy and goal strength was also negative, `pc_prag_c:g_c = -0.33`, 95% CrI [$-0.67$, $0.02$], indicating that the positive effect of goal strength on marker strength was attenuated under high pragmatic controversy.

Posterior pairwise comparisons clarified this interaction on the prediction scale. Under low pragmatic controversy, increasing goal strength clearly increased expected marker strength (mean contrast $= 0.276$, 95% CrI [$0.112$, $0.442$], $P(>0)=0.9996$). Under high pragmatic controversy, the same goal manipulation produced only a much smaller increase (mean contrast $= 0.057$, 95% CrI [$-0.110$, $0.230$], $P(>0)=0.742$). The difference between these simple goal effects was negative (mean $= -0.219$, 95% CrI [$-0.456$, $0.018$], $P(<0)=0.966$), consistent with the preregistered attenuation hypothesis.

A stricter Bayesian sensitivity model with topic random intercepts and by-participant random slopes for pragmatic controversy and goal strength preserved this qualitative pattern. In that model, the interaction remained negative, `pc_prag_c:g_c = -0.360`, 95% CrI [$-0.717$, $0.000$], with $P(<0)=0.975$, suggesting that the attenuation effect is robust as a directional pattern even under a more conservative random-effects structure. Frequentist cumulative-link mixed models converged on the same overall conclusions: propositional controversy negatively predicted marker strength, goal strength positively predicted marker strength, and the `pc_prag × g` interaction was suggestive but not definitive.

Finally, the complementary utility-threshold analysis provides a structured description of marker choice, with a small descriptive advantage over ordinary ordinal MAP regression in retrospective topic-held-out prediction. Removing marker costs and shared threshold noise preserves most of this predictive performance. Parameter diagnostics show that shared noise is scale-confounded in the full model and that the lowest threshold remains weakly constrained in the simplified model. These results limit psychological interpretations of the fitted costs, noise and threshold locations. Overall, the production data support effects of propositional controversy and speaker goal on marker choice, together with directional evidence that pragmatic controversy attenuates the goal effect.