# RSAcm pitch: theory-bridge revision

## Objective

Revise the CSP project pitch so that the earlier experiments provide a substantive empirical bridge to the new preregistered study, and so that the theoretical alternatives use linguistically transparent terminology.

## Narrative revision

The single hierarchy slide will be replaced by two evidence-led slides.

### Earlier evidence

The first slide will introduce the earlier production and comprehension studies with their design, sample sizes, and central estimates:

- Production, \(N=80\): goal \(+0.28\), pragmatic controversy \(-0.17\), and their interaction \(-0.22\).
- Comprehension, \(N=80\): *ja* \(+0.49\) and *bekanntlich* \(+0.46\) on inferred speaker goal.
- Adoption: *ja* \(+0.42\), *bekanntlich* \(+0.17\).

The ordered response coding will be identified as a descriptive measurement choice. The slide will make no semantic inference from recovered positions.

### Empirical bridge

The second slide will identify the marker-specific pattern that motivates the new study:

- contextual manipulations primarily affected *bekanntlich*, while *ja* was comparatively stable;
- the markers produced similar goal inferences and different adoption consequences;
- the production-trained threshold model overpredicted *bekanntlich* adoption under high controversy.

The bridge claim is that the earlier model captured goal-sensitive choice and inverse goal inference while leaving the linguistic source of each marker effect unresolved. The preregistered study targets that source.

## Terminology revision

All uses of *cognizer* in the deck will be replaced with **epistemic community**.

- \(G\) denotes the contextually inferred epistemic community for *bekanntlich*.
- *wie du weißt* and *wie wir wissen* overtly constrain the relevant epistemic participants or group.
- *bekanntlich* evokes knownness while leaving \(G\) contextually supplied.
- The shared RSA architecture will be written as \(S(u\mid z,G,Q)\).

## Uncontroversiality account

The label H-NOALT and the feature \(\mathrm{Alt}_{\neg p}\) will be removed from the visible theory.

The replacement is:

\[
U_H(p)=1-\mathrm{Live}_H(\neg p)
\]

\(U_H(p)\) is high when the speaker treats \(p\) as uncontroversial for the addressee: the addressee has supplied no active contrary position and does not currently treat \(\neg p\) as a live discourse possibility. This is distinct from the RSA utterance-alternative set.

The candidate model becomes:

\[
\text{H-UC:}\qquad F_{ja}=\theta_U U_H(p)
\]

Jacobs (1991), Karagjosova (2004), and Zimmermann (2012) provide the linguistic motivation.

## New linguistic diagnostic

A new slide will contrast neutral discovery with an explicitly live contrary position.

### Neutral discovery

> *Da ist ja / #bekanntlich ein Zeppelin!*

The addressee lacked prior knowledge of \(p\), while \(\neg p\) was absent as a live position.

### Explicit contrary position

> A: *Da ist bestimmt kein Zeppelin.*
> B: *Da ist #ja ein Zeppelin.*

The addressee explicitly introduces \(\neg p\).

The contrast separates the candidate accounts:

- H-KNOW penalizes *ja* in neutral discovery because the addressee lacked prior knowledge.
- H-UC licenses *ja* in neutral discovery because \(\neg p\) was not live.
- The lexical analysis of *bekanntlich* penalizes it because no relevant epistemic community was established as having access to \(p\).
- H-UC penalizes *ja* after an explicit contrary position.

## Propagation through the deck

The terminology and feature change will be propagated through:

- the public-availability diagnostic;
- the lexical-anchor slide;
- the state decomposition;
- all four candidate models;
- the composition slide;
- the production contrasts;
- the listener-inference slide;
- the model-outcome map;
- the appendix notation and references.

The experimental design, held-out comparison gates, CSP visual system, thank-you slide, and existing reference appendix structure remain stable.

## Deliverables and verification

The preserved original remains:

- `writing/pre-registration/master_preregistration_pitch.html`
- `writing/pre-registration/master_preregistration_pitch.pdf`

The revision will be:

- `writing/pre-registration/master_preregistration_pitch_v2.html`
- `writing/pre-registration/master_preregistration_pitch_v2.pdf`

Verification requires:

- consecutive visible frame numbering;
- no occurrences of `cognizer`, `H-NOALT`, or `Alt` as the uncontroversiality feature;
- citations for the uncontroversiality analysis;
- browser geometry with no slide overflow;
- working keyboard navigation;
- a refreshed 16:9 PDF;
- full-resolution review of the empirical bridge, Zeppelin contrast, model comparison, and reference appendix.
