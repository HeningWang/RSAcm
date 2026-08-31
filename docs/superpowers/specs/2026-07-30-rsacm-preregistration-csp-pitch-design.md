# RSAcm Preregistration CSP Pitch — Design Specification

Date: 2026-07-30  
Audience: Amsterdam Colloquium / formal semantics and pragmatics researchers  
Format: 12–15 minute project pitch  
Outputs:

- `writing/pre-registration/master_preregistration_pitch.html`
- `writing/pre-registration/master_preregistration_pitch.pdf`

## Summary

The deck pitches the master preregistration as a theory contest about the source of the
apparent common-ground effects of German *ja*. It begins with the weakness of an assumed
marker hierarchy, uses concrete German examples to separate epistemic access from QUD and
discourse relation, introduces *bekanntlich* as a lexical KNOW/awareness anchor, and ends
with preregistered model-discriminating predictions.

The live narrative has one governing question:

> Where do the apparent common-ground effects of *ja* come from?

## Considered approaches

### A. Contradiction-first theory pitch — selected

Open with the hierarchy critique, move immediately to linguistic counterexamples, derive the
theory space from those examples, and present the experiments as adjudication.

Strengths:

- gives the project a precise theoretical gap;
- makes the examples carry the argument;
- provides a memorable reason for the model comparison;
- fits a 12–15 minute conference pitch.

Risk:

- the design details must remain compact so the theory remains dominant.

### B. Marker-by-marker linguistic tour

Introduce *bekanntlich*, *ja*, *ja bekanntlich*, and overt KNOW expressions in sequence,
then synthesize the theory contest.

Strengths:

- gives each expression careful linguistic treatment;
- works well for a longer seminar.

Risk:

- the central gap arrives late and the deck can feel descriptive.

### C. Preregistration roadmap

Lead with research questions, study stages, sample-size simulation, and analysis commitments.

Strengths:

- foregrounds rigor and feasibility;
- suits a methods-oriented audience.

Risk:

- weakens the project-pitch energy and leaves the linguistic contribution less salient.

## Chosen narrative

The contradiction-first approach is selected. The theory and examples occupy the first two
thirds of the live deck. Experimental design appears only after the candidate accounts make
different qualitative predictions.

## Slide architecture

The deck contains 19 physical pages and 13 numbered narrative frames.

1. **Title** — “Does German *ja* encode common ground?”
2. **The problem** — an imposed hierarchy supplies an unsurprising result.
3. **Diagnostic 1: sharedness is insufficient** — *Das ist ja mein Hund.*
4. **Diagnostic 2: speaker-private background** — the Cedrick/Didi continuation.
5. **Diagnostic 3: availability and acceptance diverge** — public-but-disputed \(p\).
6. **The lexical anchor** — overt KNOW, implicit cognizer, and no KNOW morphology.
7. **Section break** — “A source question”
8. **State decomposition** — access, public availability, acceptance, alternatives, QUD role.
9. **Four candidate accounts** — H-KNOW, H-NOALT, H-REL, H-HYBRID.
10. **Composition** — why *ja bekanntlich* is a joint-feature test.
11. **Section break** — “A preregistered contest”
12. **Core design** — four information states crossed with main/background QUD role.
13. **Speaker predictions** — the decisive crossing contrasts C1–C4.
14. **Listener inversion** — which latent state listeners recover from each form.
15. **Model comparison** — shared architecture, held-out prediction, winner rules.
16. **Contribution** — what each possible outcome teaches semantics and pragmatics.
17. **Thank you**
18. **Appendix · References 1/2**
19. **Appendix · References 2/2**

## Visual system

The deck follows the approved XeliHerb-derived CSP anchor:

- fixed 1280×720 canvas;
- white background and Lato/system sans-serif;
- Independence text and Glaucous blue accents;
- short blue title bar at upper left;
- lower-left visible frame numbers;
- geometric white/blue section slides;
- unnumbered title, section, thank-you, and reference pages;
- `@page { size: 1280px 720px; margin: 0; }`.

Composition rules:

- one dominant claim or visual relation per slide;
- large German examples with compact English translations;
- minimal cards;
- CSS-built diagrams and matrices;
- no empirical result plots from the earlier hierarchy study;
- author–year citations at lower right;
- two compact reference pages after the thank-you slide.

## Key visual components

### Linguistic example slides

Each example slide uses:

- a large German target sentence;
- a smaller English translation;
- a two-column prediction contrast;
- one bottom-line diagnostic claim.

### Lexical anchor slide

A three-column structure:

1. *wie du weißt / wie wir wissen*: KNOW and cognizer overt;
2. *bekanntlich*: KNOW root overt, cognizer implicit;
3. *ja*: no KNOW morphology, strong QUD/discourse diagnostics.

The columns are treated as sources of lexical transparency. They do not form a strength
scale.

### Model slide

Four horizontal model lanes share the same production architecture and differ only in the
feature licensed for *ja*:

- \(K_H(p)\) / \(A_H(p)\);
- \(1-\mathrm{Alt}_{\neg p}\);
- \(\mathrm{Rel}(p,q,Q)\);
- regularized combination.

### Prediction slide

A compact state-by-role matrix highlights:

- private-background rescue for *ja*;
- public-dispute penalty for *ja*;
- public-awareness profile for *bekanntlich*;
- public-background concentration for *ja bekanntlich*.

Arrows and cell emphasis show predicted crossings. The matrix contains no globally ordered
marker axis.

## Content boundaries

- Existing production and comprehension findings are described as exploratory motivation
  only if they appear.
- The deck presents planned studies and registered predictions in future tense.
- The core claim concerns the source of epistemic/common-ground effects.
- Persuasion, adoption, and behavioral reactance remain outside the pitch.
- Cross-linguistic generalization appears only as future extension.

## Interaction and export

- Arrow keys, Page Up/Down, Home, End, and space navigate the deck.
- Clicking the left or right half moves backward or forward.
- Print CSS produces one exact 1280×720 page per slide.
- The deck remains self-contained and has no CDN, remote font, MathJax, or image dependency.

## Validation contract

Before delivery:

1. HTML has 19 slide sections.
2. Visible frames are consecutive 1–13.
3. Every substantive citation maps to a reference entry.
4. Placeholder scan is empty.
5. Browser audit reports zero overflow at 1280×720.
6. Keyboard traversal reaches every slide.
7. PDF has 19 pages at 960×540 pt.
8. HTML and PDF are visually inspected through a contact sheet and full-size checks of the
   title, densest prediction slide, model slide, thank-you slide, and both reference pages.

## Accepted risks

- The final German wording of confirmatory items remains part of the locked addendum.
- The presentation therefore uses published diagnostics and preregistration templates.
- Exact sample sizes remain simulation-selected and appear as a registration feature rather
  than a numeric headline.
