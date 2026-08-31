# RSAcm Pitch Theory-Bridge Revision Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use $superpower-subagents (recommended) or $superpower-executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking via update_plan.

**Goal:** Produce a revised CSP project-pitch deck that connects the earlier experiments to the new preregistered theory contest and replaces the cognizer/no-alternative terminology with epistemic-community and uncontroversiality analyses.

**Architecture:** Preserve the approved HTML/PDF pair and create a `v2` sibling pair. Revise the narrative in the standalone HTML, propagate the theoretical terminology through every affected slide, refresh the PDF, and verify the HTML and PDF as synchronized fixed-size 16:9 decks.

**Tech Stack:** Standalone HTML/CSS/JavaScript, CSP presentation template conventions, headless Chromium PDF export, Playwright browser QA, Poppler PDF inspection.

---

### Task 1: Freeze the approved deck and create the revision

**Files:**
- Preserve: `writing/pre-registration/master_preregistration_pitch.html`
- Preserve: `writing/pre-registration/master_preregistration_pitch.pdf`
- Create: `writing/pre-registration/master_preregistration_pitch_v2.html`
- Create: `writing/pre-registration/master_preregistration_pitch_v2.pdf`

- [ ] **Step 1: Record hashes of the approved pair**

Run:

```bash
shasum -a 256 writing/pre-registration/master_preregistration_pitch.html writing/pre-registration/master_preregistration_pitch.pdf
```

Expected: two hashes recorded for the final preservation check.

- [ ] **Step 2: Copy the approved HTML to the revision path**

Run:

```bash
cp writing/pre-registration/master_preregistration_pitch.html writing/pre-registration/master_preregistration_pitch_v2.html
```

Expected: the two HTML files are byte-identical before revision.

- [ ] **Step 3: Verify the starting copy**

Run:

```bash
cmp writing/pre-registration/master_preregistration_pitch.html writing/pre-registration/master_preregistration_pitch_v2.html
```

Expected: exit code 0.

### Task 2: Replace the hierarchy summary with an empirical bridge

**Files:**
- Modify: `writing/pre-registration/master_preregistration_pitch_v2.html`

- [ ] **Step 1: Add compact empirical-bridge components**

Add CSS for a three-stage study pipeline, estimate rows, and marker-specific residual callouts. Reuse CSP colors and the existing fixed 1280×720 geometry.

- [ ] **Step 2: Replace the assumed hierarchy slide with the earlier-study slide**

Include:

```text
Production, N=80
goal: +0.28, P(>0)=1
pragmatic controversy: -0.17, P(<0)=.98
goal × controversy: -0.22, P(<0)=.97

Comprehension, N=80
inferred goal: ja +0.49; bekanntlich +0.46
adoption: ja +0.42; bekanntlich +0.17
```

Label the ordered response coding as a descriptive measurement decision.

- [ ] **Step 3: Insert a second bridge slide**

State the three marker-specific observations:

1. contextual manipulations primarily affected *bekanntlich*, while *ja* was comparatively stable;
2. inferred-goal effects were similar and adoption consequences diverged;
3. the production-trained model overpredicted *bekanntlich* adoption under high controversy.

End with the source question:

```text
Which effect comes from lexical epistemic constraints, uncontroversiality,
epistemic-community anchoring, or QUD relation?
```

- [ ] **Step 4: Run content checks**

Run:

```bash
rg -n "Production, N=80|0.28|0.49|overpredicted|source question" writing/pre-registration/master_preregistration_pitch_v2.html
```

Expected: every bridge component appears.

### Task 3: Add the Zeppelin diagnostic and epistemic-community analysis

**Files:**
- Modify: `writing/pre-registration/master_preregistration_pitch_v2.html`

- [ ] **Step 1: Insert the neutral-discovery versus contrary-position slide**

Use:

```text
Da ist ja / #bekanntlich ein Zeppelin!

A: Da ist bestimmt kein Zeppelin.
B: Da ist #ja ein Zeppelin.
```

Explain that neutral discovery combines absent prior addressee knowledge with no live contrary position. The explicit contrary-position context makes \(\neg p\) live.

- [ ] **Step 2: State the separating predictions**

Include:

```text
H-KNOW: neutral discovery penalizes ja.
H-UC: neutral discovery licenses ja; explicit contrary position penalizes it.
bekanntlich: neutral discovery lacks an established epistemic community for p.
```

- [ ] **Step 3: Replace cognizer terminology**

Replace all visible uses of `cognizer` with `epistemic community`, use \(G\) for the relevant community, and change the shared architecture to:

```text
S(u | z,G,Q) ∝ exp α [ I_Q + F_m − cost(u) ]
```

- [ ] **Step 4: Verify the terminology**

Run:

```bash
rg -n -i "cognizer" writing/pre-registration/master_preregistration_pitch_v2.html
```

Expected: no matches.

Run:

```bash
rg -n "epistemic community|z,G,Q" writing/pre-registration/master_preregistration_pitch_v2.html
```

Expected: the lexical anchor, composition, and model architecture use the revised terminology.

### Task 4: Replace H-NOALT with the referenced uncontroversiality account

**Files:**
- Modify: `writing/pre-registration/master_preregistration_pitch_v2.html`

- [ ] **Step 1: Replace the state feature**

Remove visible uses of \(\mathrm{Alt}_{\neg p}\). Define:

```text
U_H(p) = 1 − Live_H(¬p)
```

Explain that \(U_H(p)\) concerns whether the addressee treats \(\neg p\) as a live discourse position. Keep RSA utterance alternatives as a separate architecture component.

- [ ] **Step 2: Replace the candidate model**

Use:

```text
H-UC
F_ja = θ_U U_H(p)
```

Prediction:

```text
Prior ignorance can license ja when ¬p is absent as a live position;
explicit doubt or disagreement lowers licensing.
```

- [ ] **Step 3: Propagate the account**

Update the public-disputed diagnostic, hybrid formula, production contrasts, model comparison labels, outcome map, and appendix notation.

- [ ] **Step 4: Add linguistic references**

Add compact appendix entries for:

- Jacobs (1991), “On the semantics of modal particles”
- Karagjosova (2004), *The Meaning and Function of German Modal Particles*
- Zimmermann (2012), “Discourse particles”

Use these citations on the uncontroversiality and Zeppelin slides.

- [ ] **Step 5: Verify the account**

Run:

```bash
rg -n "H-NOALT|Alt<sub>|Alt¬|Alt_" writing/pre-registration/master_preregistration_pitch_v2.html
```

Expected: no matches.

Run:

```bash
rg -n "H-UC|U<sub>H</sub>|Live<sub>H</sub>|Jacobs|Karagjosova|Zimmermann" writing/pre-registration/master_preregistration_pitch_v2.html
```

Expected: the definition, candidate, predictions, and citations all appear.

### Task 5: Restore narrative numbering and static integrity

**Files:**
- Modify: `writing/pre-registration/master_preregistration_pitch_v2.html`

- [ ] **Step 1: Renumber narrative frames**

Number content slides consecutively. Leave the title, section slides, thank-you slide, and appendix slides unnumbered.

- [ ] **Step 2: Check physical and visible counts**

Run:

```bash
rg -c '<section class="slide' writing/pre-registration/master_preregistration_pitch_v2.html
```

Expected: 21 physical pages after the empirical bridge and Zeppelin diagnostic add two net pages.

Run a script or browser evaluation that extracts `.slide-num` values.

Expected: 15 visible narrative frames numbered 1 through 15.

- [ ] **Step 3: Run placeholder and dependency checks**

Run:

```bash
rg -n "TODO|TBD|FIXME|Placeholder|https?://" writing/pre-registration/master_preregistration_pitch_v2.html
```

Expected: no placeholders or remote dependencies.

### Task 6: Refresh and verify the deliverables

**Files:**
- Create: `writing/pre-registration/master_preregistration_pitch_v2.pdf`
- Verify: `writing/pre-registration/master_preregistration_pitch_v2.html`

- [ ] **Step 1: Refresh the sibling PDF**

Run:

```bash
bash /Users/heningwang/.codex/skills/csp-html-presentation/scripts/refresh-pdfs.sh writing/pre-registration/master_preregistration_pitch_v2.html
```

Expected: `master_preregistration_pitch_v2.pdf` is regenerated.

- [ ] **Step 2: Verify browser geometry and navigation**

Open the HTML at 1280×720. Check:

```text
physical pages = 21
visible frames = 15
frame numbers consecutive = true
overflow = []
ArrowRight advances one slide
ArrowLeft returns one slide
```

- [ ] **Step 3: Verify PDF structure**

Run:

```bash
pdfinfo writing/pre-registration/master_preregistration_pitch_v2.pdf
```

Expected: 21 pages at 960×540 points.

- [ ] **Step 4: Inspect representative pages**

Rasterize and inspect:

- earlier-study evidence;
- empirical bridge;
- Zeppelin diagnostic;
- H-UC model comparison;
- production crossing;
- references and notation.

- [ ] **Step 5: Verify the preserved original**

Re-run the hashes from Task 1.

Expected: the original HTML and PDF hashes are unchanged.

- [ ] **Step 6: Stage and commit only the revision artifacts**

Run:

```bash
git add docs/superpowers/plans/2026-07-30-rsacm-pitch-theory-bridge-revision.md writing/pre-registration/master_preregistration_pitch_v2.html writing/pre-registration/master_preregistration_pitch_v2.pdf
git diff --cached --check
git commit -m "feat: deepen RSAcm pitch theory bridge"
```

Expected: the commit contains the plan and the `v2` HTML/PDF only; unrelated working-tree changes remain unstaged.
