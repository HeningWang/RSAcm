# Empirical paradigms for testing a common-ground-management RSA model of German *ja* vs *bekanntlich* (CogSci 2027 and a production counterpart)

Scope and status labels. These notes build on `reports/共识标记 RSA 重建可行性.md` and `research_notes/共识标记 RSA 重建可行性/*.md`. Material already covered there is cited only briefly (Döring & Repp's forced choice, Seemann & Scheffler's Prolific studies, Thoma et al., Fang et al., Pulapura et al., Barnett et al., Cremers et al., Yoon et al., Bohn et al.). "Full text" means I read the methods or results text, usually extracted from the PDF with `pdftotext`. "Snippet" means search-result or abstract level only. Everything under "Inferences" is my reasoning and is not a claim made by any source. Project-internal facts (prior Prolific runs, variance components) were computed from the repo's `data/*.csv` and `analysis/comprehension_exp/data/analysis_data.csv` on 2026-10-17.

Latent variables of the planned CG-RSA listener, used throughout (from the earlier report): w/θ is the truth of p or the value of the recommended action A. C_S is the speaker-assumed CG status of p ∈ {dyadically shared, community-known, private/new}. k_H is whether the hearer already knows p. β is the speaker's persuasive goal or type. r is speaker reliability.

---

## 1. Paradigms for measuring inferences about the speaker's CG assumptions and hearer knowledge

### Takeaway
The best-validated online paradigm for "what is the speaker committed to or assuming" is the Tonhauser/Degen slider family. A named speaker's utterance is overheard, and participants answer a question about the speaker's mental state ("Is X certain that…?" for projection, "Is X asking whether…?" for at-issueness) on a no–yes slider. Priors are elicited in a separate first block ("How likely is it that…?"). This format transfers directly to CG questions such as "Geht Anna davon aus, dass Ben schon weiß, dass p?". Response-choice and rejection paradigms (Syrett & Koev's forced choice between "No, that's not true" and "Hey, wait a minute"; Cummins et al.'s naturalness ratings of "Yes, although…" / "No, because…") are the established way to probe whether secondary content is directly deniable. That is exactly the predicted *ja* vs *bekanntlich* contrast, and no study has tested it yet.

### Cited Findings
**"Certain that" (projection) and "asking whether" (at-issueness) diagnostics**
- Tonhauser, Beaver & Degen (2018), Exp. 1a (full text):
  - Cover story: participants "imagine that they are at a party and that, upon walking into the kitchen, they overhear somebody ask another person a question."
  - Diagnostics: projection was measured as "Is Patrick certain that Martha's new car is a BMW?" and at-issueness as "Is Patrick asking whether Martha's new car is a BMW?". Both used a slider marked "no" at one end and "yes" at the other.
  - The authors describe the "certain that" diagnostic as one that "more directly assesses speaker commitment" than earlier acceptability or "surprise" diagnostics.
  - Sample and design: 250 MTurk participants were recruited and 210 analysed, after excluding 29 non-native speakers and 11 who failed controls. Each participant saw 15 polar questions (9 targets and 6 main-clause controls) twice, in two blocks, for 30 trials in total.
  - Results: at the expression level, projectivity and not-at-issueness correlated at r = .85 (r = .45 without collapsing over lexical contents). The lme4 effect of at-issueness was β = 0.37, SE = 0.10.
  - Exp. 1b used 20 polar questions × 2 blocks = 40 trials.
  - Sources: [Tonhauser, Beaver & Degen 2018, *J. Semantics* 35(3), PDF](https://alpslab.stanford.edu/papers/2018TonhauserBeaverEtAl.pdf); [OUP](https://academic.oup.com/jos/article/35/3/495/5042798)
- Earlier diagnostics, as listed by the same paper (full text): compatibility judgments, "how surprised they would be to learn the relevant content", and an "indirect implication judgment" (whether "some individual would perform a particular action after hearing an utterance"; Tonhauser et al. 2013). That last format is essentially a third-person adoption measure. — [Tonhauser et al. 2018](https://alpslab.stanford.edu/papers/2018TonhauserBeaverEtAl.pdf)
- Degen & Tonhauser (2025), Exp. 1 (full text):
  - Sample and pay: 600 MTurk participants recruited, paid $2.20; 505 analysed (10,100 data points).
  - Trials: 78 per participant. The **prior block came first for everyone**: "How likely is it that…?", with a slider from "impossible" (0) to "definitely" (1). The at-issueness and projection blocks followed in random order, each with 6 controls used as attention checks.
  - Items: 20 clauses × 20 predicates. A "fact" manipulated each clause's prior.
  - Analysis: one Bayesian beta regression per predicate in brms. An ELPD comparison (`loo_compare`) favoured regular beta regression over ZOIB on these data.
  - Findings: the prior-belief effect on projection held across predicates, and prior beliefs did not affect at-issueness.
  - Source: [Degen & Tonhauser 2025, *Glossa Psycholinguistics* 4(1):19, doi:10.5070/G6011.20798](https://doi.org/10.5070/G6011.20798)
- Degen & Tonhauser (2022), *Language* 98(3) (full text, methods only):
  - Six experiments with the "certain that" diagnostic on a gradient slider (Exp. 1a: 300 MTurk participants at $0.75; later experiments: 600 recruited at about $1–1.21).
  - Exclusions were heavy: 164/600 and 225/600 in two experiments.
  - All analyses used brms.
  - Source: [Degen & Tonhauser 2022, lingbuzz/005360](https://lingbuzz.net/lingbuzz/005360/current.pdf)

**Inferring a speaker's knowledge state from how they speak**
- Rubio-Fernández & Jara-Ettinger (CogSci 2018; full text):
  - Task: listeners jointly inferred the referent and the speaker's knowledge state (which cell was the speaker's "blind spot", i.e., what was in common ground) from over- and under-specified descriptions. They answered on 2-D trackpads, where distance to a corner encoded certainty. N = 60 MTurk.
  - Prior: expectations about speaker redundancy came from a **separate parameter-estimation study** (N = 50) in which participants chose "which of two utterances an average speaker would use".
  - Results: the joint-inference model correlated with belief inferences at r = 0.95 [0.92, 0.97]. A lesioned model reached only 0.55 [0.28, 0.75].
  - This is the closest precedent for a listener jointly inferring the world and the speaker's assumed CG with a measured speaker prior.
  - Source: [Rubio-Fernández & Jara-Ettinger 2018, PDF](https://cscl.yale.edu/docs/2018/CommonGround_Cogsci2018.pdf)

**Rejection and denial paradigms ("Hey, wait a minute", direct dissent, "Yes/No, but")**
- Syrett & Koev (2015; full text, Exp. 1 methods):
  - Task: a forced choice between a **direct rejection** ("No, that's not true—…") and an **indirect rejection** ("Hey, wait a minute. Sophie isn't a classical violinist.").
  - Sample: 42 undergraduates in the lab, 12 test items, about 15–20 minutes.
  - Results: nominal appositives and medial appositive relative clauses were largely not at issue (indirect rejection preferred), but sentence-final ARCs could be the target of direct rejection. False appositives made whole sentences "False".
  - Sources: [Syrett & Koev 2015, *J. Semantics* 32(3): 525–577, author PDF](https://sites.rutgers.edu/kristen-syrett/wp-content/uploads/sites/40/2018/09/Syrett-Koev_experimental-appositives_15.pdf); [CRIS record](https://cris.iucc.ac.il/en/publications/experimental-evidence-for-the-truth-conditional-contribution-and-/)
- Cummins, Amaral & Katsos (2013; full text):
  - Background: the HWAM test goes back to Shanon (1976) and von Fintel (2004).
  - Task: participants rated the naturalness (1–5) of four answers to polar questions with presupposition triggers: (i) "Yes", (ii) "Yes, although [¬presupposition]", (iii) "No [¬assertion]", (iv) "No, because [¬presupposition]".
  - Sample: N = 20 (Cambridge), four lists.
  - Results: background-addressing "No, because…" was significantly preferred over "Yes, although…" (all p < .01), and the size of the effect varied by trigger.
  - Source: [Cummins, Amaral & Katsos 2013, SuB 17: 201–218](https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/view/341)
- Destruel, Velleman, Onea, Bumford, Xue & Beaver re-examined the "Yes, but" test across English, French, Hungarian and **German**. They argue it diagnoses at-issueness, and that cleft exhaustivity is not at issue (snippet; author list partly unverified). — [Iowa record, *Experimental Perspectives on Presuppositions*, Springer, doi:10.1007/978-3-319-07980-6_6](https://iro.uiowa.edu/esploro/outputs/bookChapter/A-Cross-Linguistic-Study-of-the-Non-at-issueness/9984222809002771); related German study of exclusives and clefts — [SALT 25 abstract](https://web.stanford.edu/dept/linguistics/events/salt25/abstracts/salt25_submission_30.pdf)
- Pearson's modified HWAM frame "Hey, wait a minute. I didn't know…" is argued to diagnose *speaker* presupposition rather than semantic presupposition (snippet). — [Rothschild AAM, citing the HWAM literature](https://discovery-pp.ucl.ac.uk/10057412/1/Rothschild_Independence%20Day_AAM.pdf)
- For *ja*, Döring (2016) holds that rejecting the CG condition must be meta-level ("Woher soll ich das wissen?"), while plain "Nein" targets only p. Earlier notes flagged as an untested hypothesis that *bekanntlich* may be directly deniable ("Das ist überhaupt nicht bekannt!"). — [Döring 2016](https://edoc.hu-berlin.de/18452/20218) (via `consensus_marker_semantics.md`)

**Dependent-measure sensitivity**
- Degen & Goodman (2014; full text) compared three measures in one cover story, all on MTurk:
  - Exp. 1, sentence verification (N = 48), and Exp. 2, word-probability ratings (N = 52; sliders for how likely the speaker would use each of four words, normalized per participant), both showed the predicted QUD and set-size effects.
  - Exp. 3, sentence interpretation (N = 48; sliders over five possible worlds), showed **no** context effects (all ps > .39).
  - The authors argue the first two measures are effectively production-like.
  - Source: [Degen & Goodman 2014, CogSci 36: 397–402](https://escholarship.org/uc/item/97t2w1f3)

### Inferences
- **Direct speaker-belief questions are the most model-transparent CG measure.** A CG-RSA listener outputs P_L1(C_S | u, context). The "certain that" format is already a question about a named speaker's mental state, so the cleanest operationalization of C_S is a pair of sliders with the same structure:
  - dyadic CG: "Geht Anna davon aus, dass Ben schon weiß, dass p?"
  - community CG: "Geht Anna davon aus, dass p allgemein bekannt ist?"
  
  A commitment slider ("Ist Anna sich sicher, dass p?") then separates the commitment strength of *soviel ich weiß* from CG status.
- **Family-of-sentences diagnostics do not transfer to *ja*.** Embedding under questions, modals or negation is ruled out because *ja* is essentially restricted to declarative (and exclamative) assertions. Projection-style tests therefore cannot be run on *ja* in the usual way. CG content must be probed with direct speaker-belief questions or rejection paradigms. This is a design constraint, not a finding from a source.
- **A rejection-choice trial is the cheapest way to test the not-at-issue (*ja*) vs negotiable (*bekanntlich*) asymmetry.** It follows Syrett & Koev's forced-choice format. Example options:
  - "Ja, stimmt."
  - "Nein, das stimmt nicht."
  - "Moment mal – woher soll ich das denn wissen?" (targets dyadic CG)
  - "Moment mal – so allgemein bekannt ist das aber nicht!" (targets the community claim)
  
  Predicted pattern: *ja* draws "woher soll ich das wissen" when p is hearer-new, *bekanntlich* draws "so bekannt ist das nicht", and bare p draws "Nein".
- **Pilot the CG sliders for sensitivity before the main run.** Degen & Goodman found the most "natural" interpretation slider insensitive to context. If the CG sliders turn out flat, a production-like measure ("Was würde Anna am ehesten sagen?") may be more sensitive.

### Gaps
- I found no experiment on any German consensus marker (*ja*, *bekanntlich*, *wie wir wissen*) using "certain that", rejection or speaker-belief diagnostics. I found no German-language "certain that" projection study either.
- I could not verify whether Destruel et al. tested German with a "No, but" variant or only "Yes, but".
- I found no experimental test of English *of course* (Kroll & Roberts) or *as you know* that measures inferred hearer knowledge (searched; only theory found).

---

## 2. Paradigms on German particles: how items and contexts were built

### Takeaway
Experimental work on German modal particles is small and almost entirely about **acceptability and discourse relations**, not about CG inference or persuasion. It covers Döring & Repp's forced lexical choice, Seemann & Scheffler's Prolific acceptability and connective-insertion tasks, Müller's acceptability studies of particle combinations, and Claus et al.'s response-particle ratings. The one German persuasion study that comes close, Thoma et al. (2023), concerns presupposition triggers, not particles. It is the best template for German persuasion items and ratings: 20–24 items, a neutral vs supporting context, a 4-item persuasiveness composite, and fewer than about 100 ratings per session.

### Cited Findings
- **Already covered in earlier notes.** Döring & Repp ran a forced lexical choice among JA/DOCH/SCHON with N = 48 and controversial topics (wind farms, home schooling); *ja* was chosen at .652 in Background vs .296 in Justify. Seemann & Scheffler ran Exp. 1 (acceptability, N = 92, Prolific, 7-point) and Exp. 2 (connective insertion, N = 100), where *ja* raised *deshalb* choice from 6.99% to 17.34%. — [Döring & Repp 2019](https://doi.org/10.1515/9783110623093-002); [Seemann & Scheffler 2025, *Dialogue & Discourse* 16(1)](https://aclanthology.org/2025.dnd-16.1.pdf)
- **Thoma, Becker & Kißler (2023; full text):**
  - Persuasiveness measure: in all three German studies, persuasiveness was a **composite of four 7-point items** adopted from Thomas et al. (2019): effectiveness ("motivates me to purchase"), capability ("has the potential to influence consumer behavior"), **quality ("the advertising text is trustworthy")** and relevance. A separate acceptability item asked "How reasonable is the advertising message?" (1–4).
  - Context manipulation: a *neutral* context sentence (presupposition is discourse-new and must be accommodated) vs a *supporting* one.
  - Sample sizes: Study 1, N = 124 (online via social networks, prize draw), 20 trials with 5 per condition, OpenSesame/JATOS. Study 2, N = 83. Study 3, N = 76 (lab eye-tracking), 24 items selected from 40.
  - Analysis: lmer with deviation coding, plus clmm for acceptability.
  - Session length: the authors report that "participants lost their motivation if we included more than 24 trails with five questions per item, that is, 100 rating responses in total."
  - Self-identified limitation: neutral contexts did not make content discourse-new "in a categorical sense".
  - Source: [Thoma et al. 2023, *Applied Psycholinguistics* 44(5): 816–843, PDF](https://madoc.bib.uni-mannheim.de/64687/1/presuppositions-are-more-persuasive-than-assertions-if-addressees-accommodate-them-experimental-evidence-for-philosophical-reasoning.pdf)
- Sonja Müller's (2018) monograph on particle combinations (*ja doch*, *halt eben*, *doch auch*) combines acceptability studies and corpus searches with a Farkas & Bruce discourse model (snippet). — [Refubium FU Berlin](https://refubium.fu-berlin.de/handle/fub188/22010)
- Claus, Meijer, Repp & Krifka ran four acceptability experiments on German response particles (*ja/nein/doch*) to positive and negative assertions. Talk slides describe a 1–7 rating design with 48 participants (snippet). This is a German template for rating *responses* to assertions, i.e., the format a rejection-choice task would use. — [Claus et al., *Semantics & Pragmatics* 10](https://semprag.org/index.php/sp/article/view/sp.10.19); [slides](https://amor.cms.hu-berlin.de/~h2816i3x/Talks/SIAS_Response_Particles.pdf)
- A 2026 *J. Pragmatics* cross-linguistic rating study (Utrecht) found *doch*/*toch* more acceptable in causal than in circumstance or condition relations (snippet). — [Utrecht research portal](https://research-portal.uu.nl/en/publications/doch-and-toch-as-discourse-signals-in-german-and-dutch-a-cross-li/)
- I found no persuasiveness rating study of *ja* or *doch* (searched in German and English). Unger (2016) argues theoretically that *ja*/*doch* suit premises that "do not need much evidential strengthening but would benefit from some such effect" (snippet). — [Unger, *Studia Linguistica UIC*](https://ejournals.eu/en/journal/studia-linguistica-uic/article/degrees-of-procedure-activation-and-the-german-modal-particles-ja-and-doch-part-2)

### Inferences
- **Item construction recipe.** Combining Thoma et al. with the project's earlier items gives the following frame.
  - Context sentence: sets the topic and manipulates CG status. "Anna und Ben haben letzte Woche gemeinsam eine Doku gesehen, in der es hieß, dass p" (dyadic shared) vs "Ben hat sich mit dem Thema noch nie beschäftigt" (hearer-new).
  - Target turn by a named speaker: [null] / p / p with *ja* / *bekanntlich* p, followed by the recommendation A.
  - Ratings: a short battery.
  
  Thoma's own limitation shows that "new" must be made explicit in the context, not just left as "not mentioned".
- **Use Seemann & Scheffler's relational finding as a control.** *ja* is preferred in Evidence/Justify satellites, so p should precede A in a *reason* relation, as in the project's existing items. Optionally manipulate R(p, A) (p relevant vs irrelevant to A) as a third factor in a later experiment.
- **Keep ratings per session under about 100,** following Thoma's motivation ceiling and Degen & Tonhauser's 78 trials.

### Gaps
- No item-level materials exist for *bekanntlich* in any experiment. The project's own 8 topics plus norming data are the only resource.
- I did not obtain Döring & Repp's exact item texts beyond what earlier notes quote.

---

## 3. Production paradigms for marker choice with a null option, and eliciting priors in the same participants

### Takeaway
Two production formats fit an RSA speaker S1(u | w, C_S, β) directly. One is a **forced choice among the full alternative set**, including a no-reason / "say nothing" option (Carcassi et al.: 32-sentence forced choice on Prolific; Fang et al.: N = 109 production; Rubio-Fernández & Jara-Ettinger: "which would an average speaker use"). The other is **per-option probability sliders** that are normalized (Degen & Goodman's word-probability rating, which was more context-sensitive than interpretation sliders). Running production in the same participants as comprehension, or grouping listeners by their own speaker behavior as Barnett et al. did, addresses the Cremers-style cross-task inconsistency the earlier report found in this project's data.

### Cited Findings
- Degen & Goodman (2014; full text): Exp. 2 had participants adjust a slider for each of four utterance options for how likely the speaker would use it, normalized to sum to 1 per participant. This production-like measure detected QUD and set-size effects, while the interpretation measure did not. — [Degen & Goodman 2014](https://escholarship.org/uc/item/97t2w1f3)
- Rubio-Fernández & Jara-Ettinger (2018; full text) elicited speaker priors with a binary "which of two utterances an average speaker would use" task and fed them into the listener model as a fitted beta prior. — [PDF](https://cscl.yale.edu/docs/2018/CommonGround_Cogsci2018.pdf)
- From earlier notes:
  - Carcassi, Wang, Cummins & Franke (2026): N = 201 → 186 Prolific participants, a forced choice over 32 sentences under high vs low framing, compared by PSIS-LOO — [eScholarship](https://escholarship.org/uc/item/2bq1d71z).
  - Fang et al. (2026): Exp. 1 was production (N = 109); goal-matched speaker models had the lowest BIC — [eScholarship](https://escholarship.org/uc/item/5804m2tm).
  - Barnett, Griffiths & Hawkins (2022): participants were grouped by which stick *they* would show as speakers, and this speaker-dependent RSA fit best — [arXiv 2112.03799](https://ar5iv.labs.arxiv.org/html/2112.03799).
  - Yoon et al. (2020): production was an 8-way choice under goal manipulation, N = 202, preregistered — [Open Mind](https://pmc.ncbi.nlm.nih.gov/articles/PMC7672308/).
- A null or silent utterance is a recognized RSA alternative, useful "for understanding the meaning of an utterance even without reasoning about explicit alternatives" (earlier notes). — [Scontras, Tessler & Franke 2021](https://arxiv.org/abs/2105.09867)
- Cremers, Wilcox & Spector (2023) measured each participant's prior on a slider, which was then frozen and shown during the posterior response. Separate production and comprehension groups were RSA-inconsistent (earlier notes). — [arXiv 2202.07023](https://arxiv.org/abs/2202.07023)
- Degen & Tonhauser (2025) measured priors in a first block within participants. Degen & Tonhauser (2021) found individual-level priors beat group means (BIC 2291 vs 2586; earlier notes). — [Glossa Psycholinguistics](https://doi.org/10.5070/G6011.20798); [Open Mind 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8563063/)
- Herbstritt & Franke (2019) collected production and interpretation data for simple and complex probability expressions under higher-order uncertainty and evaluated an RSA model with threshold semantics (abstract only; production task format not verified). — [Cognition 186: 50–71](https://doi.org/10.1016/j.cognition.2018.11.013)
- Qing & Franke (2014) is a speaker-oriented RSA model of gradable adjectives (SALT 24: 23–41). I could not open the PDF to verify whether the speaker's alternative was a null message (snippet). — [Tübingen record](https://publikationen.uni-tuebingen.de/xmlui/handle/10900/124255)

### Inferences
- **Production trial.** The participant takes the speaker role: "Du möchtest, dass Ben A tut", or, in an information condition, "Du möchtest Ben nur informieren". The CG state of p is described: shared with Ben / generally known but Ben has not heard it / known only to you. The participant then chooses among:
  - (1) only recommending A, with no p (null reason)
  - (2) p
  - (3) p with *ja*
  - (4) *bekanntlich* p
  - (5) optionally *soviel ich weiß* p
  
  Use either a single forced choice or five normalized sliders (Degen & Goodman). The null option enters the speaker's utterance set exactly as in RSA. Its rate under "Ben already knows p" is the speaker-side test of Kaufmann & Kaufmann's novelty requirement for bare assertion: S should either say nothing or mark p.
- **Priors in the same participants without contaminating hearer-newness.** Asking "Wusstest du, dass p?" *before* the critical trial makes p discourse-old for the participant, which destroys the k_H manipulation in second-person designs. Recommended split:
  - (a) measure prior adoption of A (no mention of p) before;
  - (b) measure "Wusstest du schon vor dieser Studie, dass p?" and belief in p *after*;
  - (c) collect topic-level p priors in a separate norming group (Degen & Tonhauser 2021 Exp. 2a style).
  
  The post-hoc "I already knew p" rate is then itself a DV. If *bekanntlich* raises self-reported prior knowledge relative to bare p, that is evidence that listeners accommodated Known_G.
- **Same participants for production and comprehension.** Production should come *after* comprehension so it does not prime marker meanings. Alternatively, run it on a separate N but with identical items, and model listener-type heterogeneity. This also tests the report's hypothesis that listeners over-read the strategic value of consensus markers.

### Gaps
- I did not find any published production experiment that offered "say nothing" as an explicit option alongside marked and unmarked assertions. The closest designs are binary endorsement and selection tasks.
- I could not verify the production procedures of Herbstritt & Franke (2019) or Qing & Franke (2014).

---

## 4. Measuring persuasion or adoption, belief update, trust and inferred goal

### Takeaway
Comparable studies use 0–100 sliders or 7-point Likert items for belief and adoption: Barnett et al.'s 0–100 belief slider; Fang et al.'s 0–100% effectiveness slider plus a speaker-type judgment; Pulapura et al.'s 7-point posterior and inferred speaker prior; Thoma et al.'s 4-item persuasiveness composite. Pre/post designs are standard in consensus-messaging research. van der Linden et al. measured perceived consensus as a 0–100% estimate before and after the message, with a +12.7-point shift, although the downstream belief effects are contested. Trust is measured either as a single "trustworthy" item (Thoma) or with McCroskey & Teven's 18-item competence/goodwill/trustworthiness semantic differential.

### Cited Findings
- van der Linden, Leiserowitz, Feinberg & Maibach (2015; full text via PMC):
  - Design: perceived scientific consensus was measured as an estimate from 0% to 100% at pre-test and post-test, with treatment vs control groups and analysis on change scores. N = 1,104 (SSI online quota sample).
  - Result: the consensus estimate rose by 12.74 points (SE 0.71), from 66.98 to 79.72, in the full sample.
  - Contested: Kahan's reanalysis argues that beliefs and policy support did not differ significantly from controls.
  - Sources: [PLOS ONE 10(2): e0118489](https://pmc.ncbi.nlm.nih.gov/articles/PMC4340922); critique: [Kahan, Cultural Cognition blog](https://culturalcognition.net/?p=1859)
- McCroskey & Teven (1999) measure source credibility with 18 semantic-differential items (6 each for competence, goodwill/caring and trustworthiness). The three factors are distinct but intercorrelated. — [McCroskey measures page](https://www.jamescmccroskey.com/measures/source_credibility.htm); *Communication Monographs* 66: 90–103
- Thoma et al. (2023) treat trustworthiness ("quality") as one of four persuasiveness items (full text). — [PDF](https://madoc.bib.uni-mannheim.de/64687/1/presuppositions-are-more-persuasive-than-assertions-if-addressees-accommodate-them-experimental-evidence-for-philosophical-reasoning.pdf)
- From earlier notes:
  - Barnett et al. (2022) used a 0–100 slider ("definitely shorter"–"definitely longer"), modelled as y ∼ N(μ + o, 0.3) and compared by WAIC/LOO — [arXiv](https://ar5iv.labs.arxiv.org/html/2112.03799).
  - Fang et al. (2026), Exp. 2 (N = 726; 3 listener instructions × 3 speaker types) used a 0–100% slider on treatment effectiveness plus a speaker-type judgment. Listener sensitivity was low, and the best α for speaker-type inference was 0.10–0.29 — [eScholarship](https://escholarship.org/uc/item/5804m2tm).
  - Pulapura et al. (2026) (N = 60, 7-point, cumulative-logit brms) measured both the *inferred speaker prior* ("A expects B to feel…") and the listener's posterior favourability of an action — [PDF](https://pragmatics.ppls.ed.ac.uk/~hannah/papers/PulapuraRohdeLassiterLai.semdial.2026.pdf).
  - Vullioud et al. (2017) measured trust behaviourally as which adviser participants followed after confident advice proved wrong — [libra.unine.ch](https://libra.unine.ch/handle/123456789/25426).
  - Yoon et al. (2016) measured goal inference with sliders rating how likely the speaker was honest, nice or mean ([eScholarship](https://escholarship.org/uc/item/6dm139m8); via the earlier report).

### Inferences
- **Mapping measures to CG-RSA latents (proposal):**

| Latent | Measure (German wording proposal) | Precedent |
|---|---|---|
| θ prior/posterior (action) | "Wie sinnvoll findest du es, A zu tun?" before vs after, 0–100 | Cremers et al. prior slider; Barnett et al. |
| P(p) | "Wie wahrscheinlich ist es, dass p?" (norming group and post) | Degen & Tonhauser prior block |
| C_S dyadic | "Geht Anna davon aus, dass Ben schon weiß, dass p?" | Tonhauser et al. speaker-belief format |
| C_S community / perceived consensus | "Geht Anna davon aus, dass p allgemein bekannt ist?" or "Wie viel Prozent der Menschen in Deutschland wissen, dass p?" | van der Linden et al. 0–100% |
| Commitment / e_S | "Ist Anna sich sicher, dass p?" | "certain that" diagnostic |
| β (goal) | "Wie sehr will Anna Ben dazu bringen, A zu tun?" | project's goal slider; Yoon et al. 2016 |
| r (trust) | "Wie vertrauenswürdig / kompetent wirkt Anna?" (2 items) | McCroskey & Teven (short form); Thoma "quality" |
| k_H | manipulated (3rd person) or "Wusstest du schon vor dieser Studie, dass p?" after (2nd person) | — |

- **Interpreting the adoption DV.** Fang et al.'s and Pulapura et al.'s weak comprehension effects suggest adoption differences between markers will be small (about 5 points, as in the project's data). Adoption should be a preregistered replication target. Goal and CG inference should be the primary model-diagnostic DVs.

### Gaps
- I found no validated German short-form trust scale for speakers in vignette studies. The McCroskey & Teven Spanish validation exists. A German version was not found.

---

## 5. Practicalities: N, items, Prolific, costs, preregistration, analysis

### Takeaway
A compact Prolific study is well within reach in about 3 months. Assume roughly 15 minutes, 16 critical trials per participant drawn from 24 topics, and 160–320 German native speakers. The project's own March 2026 runs recruited 80 German-speaking participants in about 3–5 hours each. At £9/hour plus the 33.3% academic fee, 240 participants × 15 minutes costs about £720 before VAT on fees. A simulation based on the project's own variance components suggests that N ≈ 240 gives about .8 power for a 5-point marker × hearer-knowledge interaction on adoption, while the 5-point ja–bekanntlich main effect is detectable with N ≈ 120.

### Cited Findings
- **Prolific fees and pay.** The platform fee is 33.3̅% for academia and non-profits vs 42.857% for corporate customers, and requires an institutional email. VAT is "charged on platform fees only". The minimum is £6/$8 per hour and the recommended rate is £9/$12 per hour. — [Prolific: What is your pricing?](https://researcher-help.prolific.com/en/articles/445239-what-is-your-pricing). The effective hourly rate is calculated from the median actual completion time (snippet) — [Prolific payment principles](https://researcher-help.prolific.com/en/articles/445230-prolific-s-payment-principles)
- **German participants on Prolific.** Germany is a supported participant country. Native speakers are targeted with the "first language" prescreener, with "fluent languages" as an add-on. A live audience checker gives pool size (snippet). — [Prolific help: languages prescreening](https://researcher-help.prolific.com/en/articles/445169-how-do-i-prescreen-for-participants-who-are-fluent-in-multiple-languages); [Prolific help: countries](https://researcher-help.prolific.com/en/article/2bb2f4). I found no published pool size for German native speakers.
- **Project-internal evidence (computed from repo data; not a published source).**
  - Recruitment speed: in March 2026, the norming study (N = 102) ran in 3.2 hours, production (N = 80) in 3.4 hours and comprehension (N = 80) in 5.2 hours, from first to last start time.
  - Median durations were about 1.4, 5.0 and 4.8 minutes.
  - Files: `data/norming_exp.csv`, `data/production_exp.csv`, `data/comprehension_exp.csv`.
- **Comparable sample sizes.**

| Study | N |
|---|---|
| Tonhauser et al. 2018 | 250 recruited / 210 analysed |
| Degen & Tonhauser 2025 | 600 / 505 |
| Degen & Tonhauser 2022 | 300–600 per experiment |
| Seemann & Scheffler 2025 | 92 and 100 (Prolific) |
| Döring & Repp | 48 |
| Thoma et al. 2023 | 124 / 83 / 76 |
| Carcassi et al. 2026 | 201 (Prolific) |
| Fang et al. 2026 | 109 production / 726 comprehension |
| Pulapura et al. 2026 | 60 |
| Degen & Goodman 2014 | 48–52 per experiment |

  Sources are the links in §1–§4.
- **Item counts.** 20 clauses × 20 predicates (Degen & Tonhauser); 24 items (Thoma); 15–20 lexical contents (Tonhauser et al.); 30 generics (Tessler & Goodman, via earlier notes).
- **Power rule of thumb.** Brysbaert & Stevens (2018) recommend at least 1,600 observations per condition (e.g., 40 participants × 40 items) for repeated-measures RT experiments. They describe this as well above typical practice. — [Brysbaert & Stevens 2018, *J. Cognition* 1(1):9](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6646942/). Simulation-based power for mixed models — [Kumle, Võ & Draschkow 2021, BRM](https://link.springer.com/article/10.3758/s13428-021-01546-0)
- **Slider likelihoods.** Degen & Tonhauser (2025) fit beta regressions in brms and chose regular beta over ZOIB by ELPD ([Glossa Psycholinguistics](https://doi.org/10.5070/G6011.20798)). Ordered beta (Kubinec 2023) handles exact 0/1 values (earlier notes) — [Political Analysis](https://www.cambridge.org/core/journals/political-analysis/article/ordered-beta-regression-a-parsimonious-wellfitting-model-for-continuous-data-with-lower-and-upper-bounds/89F4141DA16D4FC217809B5EB45EEE83).
- **Preregistration practice in the closest RSA work.** Bohn et al. (2021) preregistered "all procedures, sample sizes and analyses". Yoon et al. (2020) preregistered the production experiment (earlier notes). — [Bohn et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8373611); [Yoon et al. 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7672308/)
- **CogSci 2027.** Bilbao, Spain (Euskalduna Convention Centre), July 28–31, 2027. The page does not yet list the submission deadline or page limits. — [cognitivesciencesociety.org/cogsci-2027](https://cognitivesciencesociety.org/cogsci-2027/). The CogSci 2026 submission window was reported as November 26, 2025 to February 2, 2026 (snippet) — [CogSci 2026 submissions](https://cognitivesciencesociety.org/?p=216392).

### Inferences
- **Variance components from the project's comprehension data** (640 critical trials; my computation):
  - Adoption: total SD 25.0; participant-mean SD 15.4; topic-mean SD 4.9; residual SD ≈ 19.1.
  - Goal: total SD 19.8; participant SD 12.8; topic SD 4.4; residual ≈ 14.4.
  
  Topic variance is small relative to participant variance. Within-participant marker contrasts are therefore the efficient design, and between-topic covariates (needed for LOTO) need many topics, not many participants per topic.
- **Crude power simulation** (my script; normal residuals clipped to [0, 100], by-participant slope SD 4, paired z-test; *not* a brms simulation).
  - Design: 2 × 4 within-participant, 24 topics, 16 trials per participant (2 per cell).
  - **Main effect** ja − bekanntlich = 5 points: power ≈ .96 at N = 120 and ≈ .98 at N = 160.
  - **Interaction** (ja − bekanntlich larger by 5 points when p is hearer-new): power ≈ .65 at N = 160, .82 at N = 240, .89 at N = 320, .96 at N = 400. For an 8-point interaction, power ≈ .97 already at N = 160.
  - Before preregistering, redo this with brms/ordered-beta and with the CG sliders, whose effects are plausibly larger. Script: `scratchpad/power_sim.py` (session scratchpad, not committed).
- **Budget** (inference from Prolific rates). 15 minutes × £9/hour = £2.25 per participant, plus 33.3% fee = £3.00. With N = 240 that is £720, plus VAT on the £180 fee and 10–15% over-recruitment for exclusions, about £850. A production study of N = 120 × 8 minutes adds about £200.
- **Timeline for a ~Feb 2027 deadline.**
  - November 2026: items, norming, CG-RSA qualitative predictions, preregistration.
  - Early December: pilot (N ≈ 30) to check CG-slider sensitivity.
  - Mid-December or early January: main run. Given the project's recruitment speed, data collection should take about a day.
  - January: analysis and writing.
- **Preregister two things separately:**
  - the confirmatory brms contrasts: ordered-beta or beta likelihood, participant and topic random effects with maximal slopes that converge;
  - the model-based prediction: the sign pattern of the CG-RSA's qualitative predictions per DV, plus LOTO-elpd of CG-RSA vs a marker-offset baseline that shares the same link.
  
  The CogSci paper can lean on the first plus qualitative model fit. The journal paper can carry the quantitative LOTO comparison.

### Gaps
- No public figure exists for the German-native active pool on Prolific. The project's own recruitment speed is the best available evidence, and it may not hold for 240+ participants or for a study about 3× longer.
- The CogSci 2027 deadline and page limits were not yet posted (checked 2026-10-17). The 6-page limit is assumed from the user's brief.

---

## 6. Candidate designs (proposals) and predicted qualitative contrasts

### Takeaway
Three designs are worth considering, in increasing order of cost and ambition.
- **Design A:** a third-person 2 (hearer knows p: shared vs new) × 4 (null / bare / ja / bekanntlich) comprehension study with direct CG-inference sliders. It is the minimal, clean test of the CG-RSA listener and is the recommended CogSci core.
- **Design B:** a second-person persuasion study with pre/post adoption and post-hoc knowledge and consensus measures. It replicates the ja > bekanntlich adoption effect and tests the trust-mediation account.
- **Design C:** a speaker-role production study with a null option, run on the same items and ideally the same participants.

Everything in this section is my proposal or inference. The predictions are derived from the CG-RSA semantics in the earlier report, not from published results.

### Cited Findings
- Design ingredients and their precedents (all cited above):
  - speaker-belief sliders and the prior block — [Tonhauser et al. 2018](https://alpslab.stanford.edu/papers/2018TonhauserBeaverEtAl.pdf); [Degen & Tonhauser 2025](https://doi.org/10.5070/G6011.20798)
  - forced-choice rejection — [Syrett & Koev 2015](https://sites.rutgers.edu/kristen-syrett/wp-content/uploads/sites/40/2018/09/Syrett-Koev_experimental-appositives_15.pdf)
  - accommodation context manipulation and persuasiveness battery — [Thoma et al. 2023](https://madoc.bib.uni-mannheim.de/64687/1/presuppositions-are-more-persuasive-than-assertions-if-addressees-accommodate-them-experimental-evidence-for-philosophical-reasoning.pdf)
  - pre/post consensus estimates — [van der Linden et al. 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4340922)
  - production probability sliders — [Degen & Goodman 2014](https://escholarship.org/uc/item/97t2w1f3)
  - joint world/knowledge inference — [Rubio-Fernández & Jara-Ettinger 2018](https://cscl.yale.edu/docs/2018/CommonGround_Cogsci2018.pdf)
- Semantic basis for the predictions: *ja* carries a dyadic, non-at-issue CG condition that is rejectable only meta-level ([Döring 2016](https://edoc.hu-berlin.de/18452/20218)). *bekanntlich* is "evidenzbetonend" via community knowledge ([grammis](https://grammis.ids-mannheim.de/systematische-grammatik/1313)). Bare assertion signals that p is hearer-new ([Kaufmann & Kaufmann 2012](https://journals.linguisticsociety.org/proceedings/index.php/SALT/article/view/2635)). All via the earlier report.

### Inferences

**Design A: CG inference (recommended CogSci core)**
- **Frame.** Third-person "overheard conversation", following Tonhauser et al.'s party cover story. Named speaker Anna, hearer Ben, topic t with claim p and recommendation A.
- **Factor 1, k_H (context sentence):**
  - *shared*: "Anna und Ben haben gestern gemeinsam gelesen, dass p."
  - *new*: "Ben hat von diesem Thema noch nie etwas gehört."
  
  A third level, *community-known but Ben unaware* ("p stand in allen Zeitungen, aber Ben liest keine Zeitung"), would separate dyadic from community CG. Add it only if the budget allows a 3 × 4 design.
- **Factor 2, utterance:**
  - **null**: "Du solltest A." (Anna recommends A and gives no p)
  - **bare**: "p. Du solltest A."
  - **ja**: "p [ja]. Du solltest A."
  - **bekanntlich**: "Bekanntlich p. Du solltest A."
  
  The null condition is the baseline for goal, adoption and trust, which is where the earlier experiment had no anchor.
- **DVs (0–100 sliders, fixed order or blocked; at most 4 per trial):**
  - (i) dyadic CG: "Geht Anna davon aus, dass Ben schon weiß, dass p?"
  - (ii) community CG: "… dass p allgemein bekannt ist?"
  - (iii) goal: "Wie sehr will Anna, dass Ben A tut?"
  - (iv) third-person adoption: "Wie wahrscheinlich ist es, dass Ben A tut?" (an indirect implication judgment)
  
  (i) and (ii) are not asked in the null condition. An optional per-trial final forced choice among "Ja, stimmt" / "Nein, das stimmt nicht" / "Moment mal, woher soll Ben das wissen?" / "Moment mal, so bekannt ist das nicht" can be run instead as a separate cheap Exp. A2 (N ≈ 80, about 6 minutes).
- **Parameters.** 24 topics (the 8 existing ones plus 16 new, normed for P(p) and controversy); 8 conditions in Latin-square lists; 16 critical + 4 control trials per participant; about 12–15 minutes; N = 240 (power ≈ .8 for a 5-point interaction per §5).
- **Predicted qualitative contrasts (CG-RSA):**
  1. Dyadic-CG slider: ja > bekanntlich ≥ bare. Community-CG slider: bekanntlich > ja > bare. A single-scale offset model predicts the same ordering on both sliders, so a **crossover across the two sliders** is the signature result.
  2. Bare in the *shared* context should be less felicitous and should raise inferred goal relative to ja. The speaker repeats known p, so a reason other than informing is inferred. A strict novelty requirement (Kaufmann & Kaufmann) predicts a bare vs ja goal gap that is larger in *shared* than in *new* contexts.
  3. In the *new* context, ja and bekanntlich present p as known although the participant knows Ben does not know it. The listener must explain this either by Anna's false CG belief or by a persuasive goal. Prediction: the goal increase for ja/bekanntlich over bare is **larger in *new* than in *shared***. This is the marker × context interaction that offset models cannot transfer.
  4. Null vs bare: giving a reason raises inferred goal. Adoption rises only if p is a reason for A, following the Pulapura et al. caveat that unnecessary reasons can signal expected resistance.

**Design B: second-person persuasion with measured priors (replication of the adoption effect plus a trust mechanism)**
- **Frame.** As in the original experiment, the participant is the addressee ("Dein/e Gesprächspartner/in…").
- **Before:** prior adoption of A for each topic, without mentioning p (a separate block mixed with filler actions).
- **Critical trial:** the same 4 utterance conditions as Design A.
- **After each trial:** post-adoption, goal, and a 2-item trust measure (competence, trustworthiness).
- **End of session:**
  - for each topic, "Wusstest du schon vor dieser Studie, dass p?" (ja / nein / unsicher)
  - "Wie viel Prozent der Menschen in Deutschland wissen, dass p?"
  - belief in p
- **Analysis:**
  - adoption change from the measured prior, following the earlier report's ρ-update link;
  - marker × self-reported k_H on trust;
  - mediation of the ja > bekanntlich adoption gap through trust.
- **Predictions:**
  1. ja > bekanntlich on adoption change, about 5 points, replicating the earlier main effect.
  2. bekanntlich < ja on trust, **especially for participants who did not know p** (the anchor-based credibility discount).
  3. bekanntlich > bare on post-hoc "I already knew p" and on perceived consensus %. This is accommodation of Known_G, and it is a novel measurable signature.
  4. null < bare on goal.
- **Caveat.** k_H is measured, not manipulated, and post-hoc self-reports are contaminated by the marker itself. Prediction 3 *exploits* that contamination. k_H effects therefore need a norming-group baseline per topic.

**Design C: production counterpart with a null option**
- **Frame.** The participant is speaker Anna. Goal: inform vs persuade (between- or within-participant). CG state of p: shared with Ben / generally known but Ben unaware / only Anna knows it. Optionally add speaker certainty (Anna read it once vs knows it well) to license *soviel ich weiß*.
- **Response options:** {nur Empfehlung (null), p, p *ja*, *bekanntlich* p, (*soviel ich weiß* p)}, as a forced choice or as five normalized sliders following Degen & Goodman. Run this after Design A or B in the same participants, or as a separate N ≈ 120 on identical items.
- **Predicted speaker pattern:**
  - shared → ja (or null, since p is redundant as information)
  - generally known but Ben unaware → bekanntlich
  - only Anna knows → bare
  - uncertain → soviel ich weiß
  - persuade goal → more ja/bekanntlich even when p is not shared (Döring's "manipulative" use)
  
  Comparing Design C's speaker probabilities with Design A/B's listener inferences directly tests whether listeners over-read the markers' strategic value. The earlier report found production-inverted goal posteriors spanning only about 6 points, while comprehension showed a goal increase of about 11–12 points.

**Recommendation for CogSci 2027 (inference).** Run Design A with N ≈ 240 plus Design C on a separate N ≈ 120 if budget allows (about £1,050 total by the §5 estimates). Report Design A's slider crossover and interaction against qualitative CG-RSA predictions. Keep Design B, whose second-person persuasion effects are smaller, noisier and prior-dependent, for the journal paper, unless the adoption replication is judged essential for the CogSci story.

### Gaps
- The predictions above have not been simulated from an implemented CG-RSA. Before preregistration, the SCiL prototype should generate them under a few parameter settings, to check that (1) the two-slider crossover and (3) the context × marker interaction actually follow, and that a single-scale offset model cannot mimic them.
- How participants interpret "Geht Anna davon aus, dass Ben schon weiß…" in the null condition, and whether answering CG questions changes later adoption ratings (a demand effect), is unknown. Pilot with blocked vs interleaved DVs.
- Whether *bekanntlich* is felicitous in recommendation contexts with clearly niche p, and whether *ja* sounds natural in written vignettes without prosody, should be checked in norming. Seemann & Scheffler and Döring & Repp both used written stimuli, which suggests written presentation is workable.
