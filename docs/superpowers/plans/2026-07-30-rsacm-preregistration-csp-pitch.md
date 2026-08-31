# RSAcm Preregistration CSP Pitch Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use $superpower-subagents (recommended) or $superpower-executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking via update_plan.

**Goal:** Build and verify a self-contained CSP HTML/PDF project pitch that presents the RSAcm master preregistration through its theoretical gap, linguistic diagnostics, candidate models, and discriminating predictions.

**Architecture:** One standalone 1280×720 HTML file contains the CSP visual system, 19 ordered slide sections, semantic HTML diagrams, print styles, and keyboard/click navigation. The sibling PDF is generated with the CSP refresh script and verified through static, browser, PDF, and visual audits.

**Tech Stack:** HTML5, CSS, vanilla JavaScript, Playwright CLI through the CSP export script, Poppler (`pdfinfo`, `pdftotext`, `pdftoppm`), ImageMagick contact-sheet generation.

---

## File map

- Create `writing/pre-registration/master_preregistration_pitch.html`
  - self-contained deck source, styles, slide content, references, and navigation.
- Create `writing/pre-registration/master_preregistration_pitch.pdf`
  - synchronized print export generated from the HTML.
- Reference `writing/pre-registration/master_preregistration.tex`
  - source of registered theories, examples, experiments, formal model, and predictions.
- Reference `writing/pre-registration/references.bib`
  - source of citation metadata.
- Reference `docs/superpowers/specs/2026-07-30-rsacm-preregistration-csp-pitch-design.md`
  - approved deck architecture and QA contract.

### Task 1: Build the CSP document shell

**Files:**

- Create: `writing/pre-registration/master_preregistration_pitch.html`

- [ ] **Step 1: Add document metadata and CSP variables**

Create a standalone HTML5 document with:

```html
<meta name="author" content="Hening Wang">
<meta name="description" content="Theory-first pitch for a preregistered study of German ja and bekanntlich">
<title>Does German ja encode common ground?</title>
```

Define the CSP palette exactly:

```css
:root {
  --csp-text: #575463;
  --csp-text-light: #9491A1;
  --csp-text-dark: #312F37;
  --csp-blue: #6082B6;
  --csp-soft-blue: #E7ECF4;
  --csp-red: #BF4F51;
  --csp-yellow: #E6BE8A;
  --csp-opal: #A8C3BC;
  --csp-green: #4F7942;
  --white: #FFFFFF;
  --rule: #D7D8E2;
}
```

- [ ] **Step 2: Implement fixed slide geometry**

Use:

```css
.slide {
  position: relative;
  width: 1280px;
  height: 720px;
  overflow: hidden;
  padding: 30px 64px 56px;
  background: var(--white);
  break-after: page;
  page-break-after: always;
}
@page { size: 1280px 720px; margin: 0; }
```

Keep the title, section, thank-you, and reference pages unnumbered. Add the CSP upper-left
blue bar to ordinary content slides and lower-left `.slide-num` styling.

- [ ] **Step 3: Add reusable presentation components**

Implement classes for:

- `.title-slide`, `.section-slide`, `.section-mark`, `.octagon`;
- `.frame-subtitle`, `.footcite`, `.slide-num`;
- `.example-box`, `.translation`, `.diagnostic`;
- `.two-col`, `.three-col`, `.model-lane`;
- `.state-grid`, `.prediction-matrix`, `.prediction-cell`;
- `.flow`, `.flow-node`, `.flow-arrow`;
- `.reference-grid`, `.reference-entry`, `.appendix-label`;
- `.tag`, `.tag.red`, `.tag.green`, `.tag.gold`, `.tag.opal`.

Use CSS backgrounds, borders, arrows, and text. Add no external image, font, or script URL.

- [ ] **Step 4: Add 19 slide section skeletons**

Create the exact physical order:

```text
Title
The problem
Diagnostic 1
Diagnostic 2
Diagnostic 3
Lexical anchor
Section: A source question
State decomposition
Four candidate accounts
Composition
Section: A preregistered contest
Core design
Speaker predictions
Listener inversion
Model comparison
Contribution
Thank you
References 1/2
References 2/2
```

Assign visible numbers 1–13 to content slides only.

- [ ] **Step 5: Verify shell counts**

Run:

```bash
rg -c '<section class="slide' writing/pre-registration/master_preregistration_pitch.html
rg -o 'class="slide-num">[0-9]+' writing/pre-registration/master_preregistration_pitch.html
```

Expected:

- first command prints `19`;
- second command lists exactly `1` through `13`.

### Task 2: Implement the theory and linguistic-example arc

**Files:**

- Modify: `writing/pre-registration/master_preregistration_pitch.html`

- [ ] **Step 1: Write the title and problem slides**

Title:

```text
Does German ja encode common ground?
Lexical knowledge, public availability, and QUD-sensitive inference
Hening Wang · Project pitch
```

Problem slide:

```text
soviel ich weiß < ja < bekanntlich
```

Display the ordered chain with a red “assumed” tag and the registered question:

```text
If the experiment builds this order into its response space,
recovering the order gives weak theoretical leverage.
```

End with:

```text
The empirical target is preference crossing across information states and QUD roles.
```

- [ ] **Step 2: Implement Diagnostic 1**

Use the example:

```text
Das ist ja mein Hund.
‘That is ja my dog.’
```

Show two context continuations:

- shared/obvious \(p\), no licensed \(q\): degraded or incomplete;
- \(p\) explains a subsequent update \(q\): improved.

Footer: `(Viesel, 2015)`.

Bottom line:

```text
Sharedness alone underdetermines felicity.
```

- [ ] **Step 3: Implement Diagnostic 2**

Use:

```text
Cedrick hat ja vor fünf Jahren Didi geheiratet, und jetzt …
‘Cedrick married Didi five years ago, ja, and now …’
```

State explicitly that the addressee can lack prior access to \(p\). Contrast:

- H-KNOW: prior addressee knowledge licenses the particle;
- H-REL: \(p\) may enter as explanatory background for \(q\).

Footer: `(Viesel, 2015)`.

Bottom line:

```text
Speaker-private p becomes the critical test.
```

- [ ] **Step 4: Implement Diagnostic 3**

Use a matched public-source example:

```text
Der Bericht ist ja / bekanntlich am Montag erschienen.
‘The report appeared on Monday ja / bekanntlich.’
```

Show:

- public source available;
- addressee encountered the source;
- addressee disputes \(p\).

Ask:

```text
Does the marker track awareness, acceptance, or an inactive ¬p alternative?
```

Footer: `(Simons, 2025; Triesch-Herrmann & Czulo, 2024)`.

- [ ] **Step 5: Implement the lexical-anchor slide**

Use three columns:

```text
wie du weißt / wie wir wissen
KNOW relation overt · cognizer overt

bekanntlich
KNOW root overt · cognizer inferred

ja
no KNOW morphology · QUD/discourse diagnostics
```

Add the horizontal label `lexical transparency` and a bottom warning:

```text
Transparency supplies an experimental anchor; it supplies no strength order.
```

- [ ] **Step 6: Verify example text and citations**

Run:

```bash
rg -n 'Das ist ja mein Hund|Cedrick hat ja|Der Bericht ist|Viesel, 2015|Simons, 2025|Triesch-Herrmann' writing/pre-registration/master_preregistration_pitch.html
```

Expected: every example and its cited source appears.

### Task 3: Implement the model contest and composition

**Files:**

- Modify: `writing/pre-registration/master_preregistration_pitch.html`

- [ ] **Step 1: Build the “A source question” section slide**

Use the standard CSP line/octagon composition and the section title:

```text
A source question
```

- [ ] **Step 2: Build the state-decomposition slide**

Show five independent state dimensions:

```text
K_H(p)       addressee prior access
A_H(p)       addressee acceptance
Pub(p)       public availability
Alt¬p        live negative alternative
Rel(p,q,Q)   explanatory/background relation
```

Use a branching schematic from “sharedness” to the five variables. End with:

```text
Each variable can move while the others remain fixed.
```

- [ ] **Step 3: Build the four-model slide**

Use one shared header:

```text
S(u | z,C,Q) ∝ exp α [I_Q + F_m − cost(u)]
```

Add four lanes:

```text
H-KNOW    F_ja = θK K_H(p) + θA A_H(p)
H-NOALT   F_ja = θN [1 − Alt¬p]
H-REL     F_ja = θR Rel(p,q,Q)
H-HYBRID  regularized combination
```

Add a small shared-architecture strip:

```text
same alternatives · same costs · same priors · same response layer
```

Footer: `(Scontras & Tonhauser, 2025; Viesel, 2015)`.

- [ ] **Step 4: Build the composition slide**

Center:

```text
Zeit ist ja bekanntlich relativ.
```

Below it, show:

```text
ja            QUD / discourse relation
bekanntlich   awareness of p by inferred cognizer C
```

Join both arrows into:

```text
ja bekanntlich → public-background concentration
```

List the two competing predictions:

- scalar account: redundancy or blocking;
- multidimensional account: cell-specific joint advantage.

- [ ] **Step 5: Verify model labels and formulas**

Run:

```bash
rg -n 'H-KNOW|H-NOALT|H-REL|H-HYBRID|F<sub>ja|Zeit ist ja bekanntlich' writing/pre-registration/master_preregistration_pitch.html
```

Expected: all candidate labels, feature definitions, and the composition example appear.

### Task 4: Implement the preregistered design and predictions

**Files:**

- Modify: `writing/pre-registration/master_preregistration_pitch.html`

- [ ] **Step 1: Build the “A preregistered contest” section slide**

Use the standard CSP section geometry and:

```text
A preregistered contest
```

- [ ] **Step 2: Build the core-design slide**

Create a 4×2 matrix with rows:

```text
speaker-only
dyadic-shared
public-accepted
public-disputed
```

and columns:

```text
MAIN: p answers Q
BACKGROUND: p supports q
```

Add the production alternatives:

```text
Ø · ja · bekanntlich · ja bekanntlich · reformulate
```

Footer:

```text
32 item families · fully crossed within items · final N selected by simulation
```

- [ ] **Step 3: Build the speaker-prediction slide**

Use four prediction bands:

```text
C1  private-background rescue
    ℓja(S,B) − ℓja(S,M) > 0

C2  dispute sensitivity
    ℓja(PD,B) − ℓja(PA,B) < 0

C3  awareness versus acceptance
    ℓbek(PD,·) − ℓbek(PA,·) ≈ 0 or < 0

C4  compositional concentration
    [ℓja bekanntlich − ℓbekanntlich]PA,B is maximal
```

Place a large crossing sketch at right:

```text
speaker-only/background: ja > bekanntlich
public-accepted/main: bekanntlich > ja
```

- [ ] **Step 4: Build the listener-inversion slide**

Use the flow:

```text
prior P(z,Q) → speaker chooses form → listener infers z
```

Show the four between-subject inference questions:

- prior addressee access;
- public availability;
- addressee acceptance;
- speaker commitment.

Add:

```text
The same form can trigger different inferences under MAIN and BACKGROUND QUDs.
```

- [ ] **Step 5: Build the model-comparison slide**

Use three sequential gates:

```text
1. Recover parameters and generating model in simulation
2. Score common participant-held-out and item-held-out folds
3. Require critical posterior-predictive contrasts
```

Show the winner rule:

```text
Predictive gain + same direction in item holdout + recovered theory parameter
```

Use an “inconclusive” branch for failed separation or failed calibration.

- [ ] **Step 6: Build the contribution slide**

Use a four-row outcome map:

```text
H-KNOW wins   → ja carries a stable epistemic use condition
H-NOALT wins  → disagreement and live alternatives license the effect
H-REL wins    → sharedness effects emerge from QUD-sensitive discourse use
HYBRID wins   → multiple recoverable sources jointly matter
```

End with the pitch claim:

```text
The contribution is a source diagnosis for common-ground effects.
```

- [ ] **Step 7: Verify design and prediction content**

Run:

```bash
rg -n 'speaker-only|public-disputed|C1|C2|C3|C4|participant-held-out|item-held-out|source diagnosis' writing/pre-registration/master_preregistration_pitch.html
```

Expected: all core cells, contrasts, evaluation schemes, and contribution language appear.

### Task 5: Add close, references, and navigation

**Files:**

- Modify: `writing/pre-registration/master_preregistration_pitch.html`

- [ ] **Step 1: Add the thank-you slide**

Use a sparse unnumbered title-style slide:

```text
Thank you
Where do the apparent common-ground effects of ja come from?
```

Include `Hening Wang` in CSP blue.

- [ ] **Step 2: Add two reference pages**

Use the labels:

```text
Appendix · References 1/2
Appendix · References 2/2
```

Include compact entries for:

- Degen & Tonhauser 2021;
- Döring & Repp 2019;
- Grosz 2021;
- Gutzmann 2015;
- Repp 2013;
- Roberts 2012;
- Scontras & Tonhauser 2025;
- Seemann & Scheffler 2025;
- Simons 2025;
- Tonhauser, Beaver & Degen 2018;
- Triesch-Herrmann & Czulo 2024;
- Viesel 2015.

- [ ] **Step 3: Add keyboard and click navigation**

Implement:

```js
const slides = [...document.querySelectorAll(".slide")];
let index = 0;
function show(next) {
  index = Math.max(0, Math.min(slides.length - 1, next));
  slides[index].scrollIntoView({ behavior: "instant", block: "start" });
}
document.addEventListener("keydown", event => {
  if (["ArrowRight", "ArrowDown", "PageDown", " "].includes(event.key)) show(index + 1);
  if (["ArrowLeft", "ArrowUp", "PageUp"].includes(event.key)) show(index - 1);
  if (event.key === "Home") show(0);
  if (event.key === "End") show(slides.length - 1);
});
document.addEventListener("click", event => {
  show(index + (event.clientX >= window.innerWidth / 2 ? 1 : -1));
});
```

Synchronize `index` through an `IntersectionObserver` so manual scrolling preserves the next
navigation target.

- [ ] **Step 4: Run static content checks**

Run:

```bash
rg 'TODO|Your Name|Placeholder|lorem|FIXME|TBD' writing/pre-registration/master_preregistration_pitch.html
```

Expected: no output.

Run a citation/reference key check with a shell loop or JavaScript script and require every
author-year footer to have an appendix entry.

### Task 6: Export and verify the deliverables

**Files:**

- Create: `writing/pre-registration/master_preregistration_pitch.pdf`
- Modify if required: `writing/pre-registration/master_preregistration_pitch.html`

- [ ] **Step 1: Export the PDF**

Run:

```bash
bash /Users/heningwang/.codex/skills/csp-html-presentation/scripts/refresh-pdfs.sh \
  writing/pre-registration/master_preregistration_pitch.html
```

Expected: `Refreshing PDF: .../master_preregistration_pitch.pdf` and exit status 0.

- [ ] **Step 2: Verify PDF structure**

Run:

```bash
pdfinfo writing/pre-registration/master_preregistration_pitch.pdf
pdftotext writing/pre-registration/master_preregistration_pitch.pdf -
```

Require:

- 19 pages;
- page size 960×540 pt;
- title, both section titles, thank-you, and both appendix labels in extracted text;
- PDF modification time newer than HTML modification time.

- [ ] **Step 3: Run browser geometry audit**

Open the HTML in a browser and evaluate:

```js
const slides = [...document.querySelectorAll(".slide")];
const visible = slides
  .map(slide => slide.querySelector(".slide-num")?.textContent.trim())
  .filter(Boolean)
  .map(Number);
const overflow = slides.flatMap((slide, index) => {
  const frame = slide.getBoundingClientRect();
  const bad = [...slide.querySelectorAll("*")]
    .filter(el => !el.closest(".section-mark"))
    .filter(el => {
      const box = el.getBoundingClientRect();
      return box.right > frame.right + 1 || box.bottom > frame.bottom + 1;
    });
  return bad.length ? [{ page: index + 1, elements: bad.length }] : [];
});
({
  pages: slides.length,
  visibleFrames: visible.length,
  consecutive: visible.every((number, i) => number === i + 1),
  overflow
});
```

Require:

```json
{"pages":19,"visibleFrames":13,"consecutive":true,"overflow":[]}
```

- [ ] **Step 4: Rasterize and inspect**

Run:

```bash
mkdir -p /private/tmp/rsacm-prereg-pitch-pages
pdftoppm -png -r 96 writing/pre-registration/master_preregistration_pitch.pdf \
  /private/tmp/rsacm-prereg-pitch-pages/slide
magick montage /private/tmp/rsacm-prereg-pitch-pages/slide-*.png \
  -thumbnail 320x180 -tile 4x -geometry +8+8 -background white \
  /private/tmp/rsacm-prereg-pitch-pages/contact.png
```

Inspect the contact sheet and full-size pages 1, 9, 13, 17, 18, and 19. Repair clipping,
crowding, substituted glyphs, weak hierarchy, or reference overflow in the HTML, then repeat
Tasks 6.1–6.4.

- [ ] **Step 5: Run final repository checks**

Run:

```bash
git diff --check -- \
  writing/pre-registration/master_preregistration_pitch.html \
  writing/pre-registration/master_preregistration_pitch.pdf
git status --short
```

Expected:

- no whitespace errors;
- the new HTML and PDF are visible;
- unrelated `writing/.DS_Store` and preregistration changes remain untouched.

- [ ] **Step 6: Commit the deck**

Stage only:

```bash
git add \
  writing/pre-registration/master_preregistration_pitch.html \
  writing/pre-registration/master_preregistration_pitch.pdf \
  docs/superpowers/plans/2026-07-30-rsacm-preregistration-csp-pitch.md
git commit -m "feat: add RSAcm preregistration CSP pitch"
```

Confirm the commit contains exactly the plan, HTML, and PDF.

## Verification summary

- Static: 19 physical sections, 13 consecutive visible frames, no placeholders.
- Content: all three diagnostics, four models, four primary predictions, both experiments,
  and source-diagnostic payoff.
- Browser: zero overflow at 1280×720 and complete navigation.
- PDF: 19 pages at 960×540 pt with intact text and print backgrounds.
- Visual: full contact-sheet review plus full-size checks of the densest and closing pages.

## Next skill

Use `$superpower-executing-plans` for inline execution in this session. Multi-agent
delegation is outside the current task configuration.
