# Research log: epistemic-landscape RSA for German consensus markers

Purpose: hand-off state for automated research runs. Read this file first after a context reset, together with `modeling/framework_design.md` (framework, phenomenon library, protocol) and `modeling/cg_rsa_prototype/README.md` (model history).

## Ground rules (from the author)

- **Simple principles.** A good RSA model explains a complex-looking phenomenon from a few simple, cognitively plausible pragmatic principles. Do not add stipulated distinctions or stages: no hard at-issue / not-at-issue split, no per-layer thresholds, no leak rates. Theoretical assumptions are implemented as model variants and compared.
- **Framework before data.** The framework is fixed independently of particular observations and tested by cross-validation on held-out observations not used to build it.
- **Lenient success.** One or two self-consistent held-out generalisations count as a proof of concept; not every phenomenon needs to work. Report failures plainly.
- **Mark built-in results.** Mark what is derived and what is built in, and record any change made after looking at a held-out phenomenon.

## Current framework (v1)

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
| Q1 | H8 quantitative: fit α, ρ and the costs on comprehension cell means (goal ↔ E[β], adoption ↔ P(p)), then predict production choice proportions per condition (pc_prag × goal × topic) without refitting; compare with an intercept-only baseline (marginal choice rates) | `data/production_exp.csv`, `analysis/comprehension_exp/data/analysis_data.csv` | todo |
| Q2 | Diagnose why D2 (Thoma) is rare in the full model (10%); report which principle or parameter limits it | protocol samples | todo |
| Q3 | H7: consensus messages ("many believe p") shift perceived consensus more than belief | existing `many` utterance | todo |
| Q4 | H1 and H4: add a QUD component (p? vs act?); test that ja is degraded as the answer to p? and preferred when p is a reason for act | model extension | todo |
| Q5 | H3 and N2: add a hearer rejection choice (accept / "Nein" / "Woher soll ich das wissen?"); test that ja content draws meta-rejection and that bek is deniable with "Nein" | model extension | todo |
| Q6 | H2: perceptual access ("Es schneit ja!") versus news to a stranger | model extension (speaker knows the hearer can verify) | todo |
| Q7 | H6: manipulative use with shared-knowledge items but not with speaker-only items (sviw, wohl) | deceptive speaker × item | todo |
| Q8 | Write up: update `framework_design.md` §7 and the README; decide what goes into the SCiL outline | — | todo |

## Decisions log

- **2026-10-18.** Production contexts treat consensus as common ground (`known_consensus`). This follows the experimental instructions and was applied after a first look at H8.
- **2026-10-18.** Success criteria for held-out phenomena are signs or orderings only (lenient).
