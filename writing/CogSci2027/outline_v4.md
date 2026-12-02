# CogSci 2027: outline for the commitment-RSA paper (v4)

Status: outline, 2026-11-27. Replaces the October draft's model (`main.tex`, truth-conditional *ja*) with commitment RSA v4 (`modeling/mentalist_cg/commitment_v4.py`). The October draft stays as it is until the new text is written.

Format: CogSci full paper, 6 pages plus references. Check the 2027 call for the deadline (usually early February).

Authors: Hening Wang, Yuhan Guo, Michael Franke.

## Working titles

1. *Beliefs or commitments? Both: a rational speech act model of the common ground*
2. *What "Woher soll ich das wissen?" tells us about the common ground*

## Claim (one sentence)

The common ground needs both higher-order beliefs and mutual commitments: in one RSA model with a commitment lexicon, each ingredient derives its own set of phenomena, and the social meaning of *ja* needs all of them.

## Three case studies

| # | Case | Ingredient it needs | Evidence |
|---|---|---|---|
| 1 | *ja* is rejected with "Woher?", not "Nein"; an undisputable new *p* passes (Viesel's explanatory *ja*) | standing objects in the lexicon | simulation; lesion |
| 2 | *ja* tells H that S takes H to agree; the signal grows with acquaintance | standing, accountability and speaker inference together | simulation; lesion |
| 3 | Exp 1–2: commitments reveal goals; hedges rise under controversy | speaker inference (goal); standing (hedge) | 640 + 640 trials; qualitative effect table |

Pluralistic ignorance (E1) goes to the discussion as an extension: its drift survives the box lesion, so it does not support the main claim.

## 1 Introduction (1 page)

- Open with the example and the two rejections:
  - *Der Klimawandel wird ja durch menschliche Aktivitäten verursacht.*
  - "Nein" denies *p*; "Woher soll ich das wissen?" denies only that *p* was shared (Döring 2016).
- State the debate: Geurts (2024) contrasts a mentalist CG (higher-order beliefs) with a normative CG (mutual commitments; Krifka 2015; Geurts 2019; Bary 2025) and leaves their combination open.
- State the gap:
  - RSA models of the CG infer the speaker's assumed CG (Qing, Goodman & Lassiter 2016; Anderson 2021) but have no commitments and no rejection moves.
  - Commitment theories have no probabilistic listener. Asher & Lascarides (2013) add strategic reasoning, but neither graded beliefs nor hearer responses.
  - Vigilance models infer the speaker's goal but have no CG (Barnett & Griffiths 2022; Oktar et al. 2024; Fang, Hawkins, Wu & Franke 2025).
- Give the contribution: one model, five definitions, and a lesion study that shows a double dissociation.

## 2 Model (1.75 pages)

One paragraph per definition, with the equation in the text:

1. **Belief levels:** personal credence; a community's mean (pragmatic controversy); *p*'s room for disagreement between communities (propositional controversy). Self-sampling: one's own credence counts as one member of one's group.
2. **Commitment:** S is answerable to H for objects. Liability is the expected cost of challenges that H's own evidence warrants. Truth leads to an owed correction, grounds lead to blame.
3. **Lexicon:** every marker commits to *p*. The markers differ only in standing: bare none, *soviel ich weiß* S's own evidence, *ja* "H would accept *p*", *bekanntlich* "established in the public".
4. **Mentalist inference:** S chooses *u* given its credence, goal *g* and signal about H. S anticipates H's response (accept / "Nein" / "Woher?"). H inverts S.
5. **CG:** accepted objects of commitment. A challenge removes the challenged object, and acceptance commits H.

Figure 1: model diagram (reuse the poster diagram, updated to the two-move loop).

## 3 Simulations (1.5 pages)

- Method:
  - 21 phenomena, each a signed margin.
  - 100 random parameter settings with broad ranges.
  - Five variants: inclusive, mentalist (no accountability), no inference, no standing (box lexicon), box (all off).
- Table 1: lesion matrix, with rows grouped by the ingredient they need (`results/ablation_v4.csv`):
  - standing: R1, R4, P5, C2, C4, C5, A3;
  - accountability: P2, P3, A1, E1b;
  - inference: C1, C2, E2;
  - all three: E3;
  - generic (survive the box): R3, C3, P1, P4, E1a.
- Case 1 text and Figure 2: response distributions by hearer credence, for *ja* vs *bekanntlich*, at low and high disputability.
- Case 2 text and Figure 3: presumed agreement by marker and familiarity.

## 4 Experiments as a qualitative test (1 page)

- Exp 1 and Exp 2 in one paragraph each, with the poster figures shrunk to half-column width.
- Table 2: each effect, its data estimate and the share of parameter settings that derive it (`results/data_effects_v4.csv`).

| Effect | Data | Derived in |
|---|---|---|
| goal: *ja* > *sviw* | yes | 100% |
| goal: *bek* > *sviw* | yes | 100% |
| goal: *bek* ≈ *ja* | yes | 71% |
| adoption: *bek* < *ja* | yes | 73% |
| adoption lower when the group disagrees | yes | 100% |
| strong goal lowers *sviw* | yes | 100% |
| strong goal raises *bek* (group agrees) | yes | 79% |
| that shift is larger when the group agrees | yes (weak) | 24% |

- State the last row as the model's miss. The model shifts strong-goal speakers towards *ja*, and more so under disagreement.

## 5 Discussion (0.75 page)

- Commitments and beliefs do different work: the mentalist view alone misses the community and personal CG, and the normative view alone misses goal inference.
- New, testable predictions:
  - correction owed vs blame (A1, A2);
  - "Woher?" rates by disputability (R1, R2).
- Extension: bystanders who see commitments but not beliefs perceive more consensus than there is (pluralistic ignorance; Prentice & Miller 1993). Say plainly that this drift needs only silent dissent.
- Limits:
  - no ¬*p* utterances;
  - default-parameter fits are not reported;
  - the production interaction is missed.

## Open items before drafting

- Read Asher & Lascarides (2013) and Bary (2025) in full. The novelty claim against them rests on the probabilistic listener and the response moves.
- Bary's NWO project measures commitments experimentally (Yates, Bary, de Swart & van Tiel, SuB 2025, fEMG). Cite it as convergent evidence; its paradigm could test A1 and A2.
- Check with Franke how this relates to Fang, Hawkins, Wu & Franke (2025).
- R2 is trivially "derived" under the standing lesion: without standing there is no "Woher?" to avoid. Report R2 only for the full model.
