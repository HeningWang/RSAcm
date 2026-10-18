# Michael Franke's research program (2020–2026) and how a ja/bekanntlich common-ground RSA project fits it

Evidence tags used below:
- **[read]**: the page or abstract was fetched and read in this session.
- **[listing]**: title and venue only, taken from Franke's own publication list ([homepage](https://michael-franke.github.io/heimseite/)).
- **[prior notes]**: carried over from `research_notes/共识标记 RSA 重建可行性/argumentative_social_goal_rsa.md` or `rsa_evaluation_feasibility.md`. Those notes read the sources themselves.
- **[snippet]**: seen only in a search-result summary.

Everything under "Inferences" is my interpretation and is not a verified fact.

---

## Q1. What Franke published 2020–2026, grouped by theme

### Takeaway
Franke's 2020–2026 output has seven strands: (i) argumentative and strategic language use, (ii) epistemic vigilance and biased speakers, (iii) questions, answers and relevance, (iv) quantity, vagueness and probability expressions, (v) causal and conditional language, (vi) LLMs as objects of study and as components of cognitive models, and (vii) social or ToM-based reasoning. Strands (vi) and (iii) dominated 2024–2026. The most recent manuscripts (2026) are almost all about LLMs. Hening Wang co-authored three papers on the list, so he is a known collaborator.

### Cited Findings
**Position and affiliation**
- Franke is Professor of Pragmatics and Linguistics and coopted Professor of Computer Science at Tübingen. He heads the Cognitive Science & Pragmatics Lab. Lab methods listed: "theoretical work, formal and experimental pragmatics, probabilistic cognitive modeling, neural language models, cognitive and evolutionary modeling, and mechanistic interpretability". — [homepage](https://michael-franke.github.io/heimseite/) [read]; [lab site](https://cogsciprag.github.io/home/) [read]

**(i) Argumentative and strategic language (with Cummins, Carcassi, Macuch Silva)**
- Carcassi, **Wang**, Cummins & Franke (2026), "What guides utterance choice in argumentative language use?", CogSci 48. Speaker utility: U = β·log P_L0(s|⟦u⟧) + (1−β)·argstr(u,H0,H1) − cost. Five argstr functions were compared. Under PSIS-LOO, maximin and "model-free" argstr beat Merin's log-likelihood-ratio form. The hierarchical model-free model had a posterior predictive p of .407. The authors propose QUD-augmented RSA as future work. — [eScholarship](https://escholarship.org/uc/item/2bq1d71z) [prior notes]
- Cummins & Franke (2021), "Rational interpretation of numerical quantity in argumentative contexts", *Frontiers in Communication* 6. Argumentative strength is a log-likelihood ratio, and there is a "pragmatic argumentative strength". Listener discounting rules are given informally (naive, strict, bounded), with no recursive L1. — [DOI](https://doi.org/10.3389/fcomm.2021.662027) [prior notes]
- Macuch Silva, Lorson, Franke, Cummins & Winter (2024), "Strategic use of English quantifiers in the reporting of quantitative information", *Discourse Processes*. — [DOI](https://doi.org/10.1080/0163853X.2024.2413311) [prior notes]
- Macuch Silva, Cummins & Franke (2020), "Modeling manipulative language use", CogSci. — [eScholarship](https://escholarship.org/uc/item/2n23t8x8) [prior notes]
- Franke, Dulcinati & Pouscoulous (2020), "Strategies of deception: under-informativity, uninformativity and lies", *TopiCS* 12(2). — [homepage](https://michael-franke.github.io/heimseite/) [listing]
- Carcassi & Franke (2023), "How to handle the truth: A model of politeness as strategic truth-stretching", CogSci. — [homepage](https://michael-franke.github.io/heimseite/) [listing]

**(ii) Epistemic vigilance and biased speakers (with Fang, Hawkins, Wu)**
- Fang, Guan, Wu, Franke & Hawkins (2026), "Selective Truths: How Speakers Mislead and Listeners Miss It?", CogSci 48. The vigilant L1 jointly infers the state θ and the speaker goal ψ ∈ {inf, pers+, pers−}. Production results matched goal-specific speakers (BIC). In comprehension (N = 726), listeners showed "low sensitivity to underinformativity even when warned". The listener models were barely distinguishable, and a truth-default prior over speaker types fit better. — [eScholarship](https://escholarship.org/uc/item/5804m2tm) [prior notes]
- Fang, Hawkins, Wu & Franke (2025), "A computational account of epistemic vigilance: Learning from selective truths through Bayesian reasoning", CogSci 47 (abstract). These are multi-round simulations: credulous listeners are persuaded, while vigilant listeners recover the truth more slowly. — [CogSci 2025 PDF](https://journalpub.escholarship.org/cognitivesciencesociety/article/50060/galley/38022/download) [prior notes]

**(iii) Questions, answers, relevance, clarification (with Tsvilodub, Hawkins, Goodman, Warstadt, Snider)**
- Hawkins, Tsvilodub, Bergey [listed as "Berger" on Franke's homepage], Goodman & Franke (2025), "Relevant answers to polar questions", *Phil. Trans. R. Soc. B*. PRIOR-PQ is a ToM model that infers the questioner's goal and uses it to choose an overinformative answer. It beats existing models, including state-of-the-art LLMs. A goal-sensitive chain-of-thought prompt moves LLMs closer to human behaviour. — [DOI](https://doi.org/10.1098/rstb.2023.0505); [Semantic Scholar record](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1098/rstb.2023.0505?fields=title,abstract,authors,year,venue) [read: abstract]
- Warstadt, Agha & Franke (2026), "Quantifying Epistemic Relevance", *Open Mind*. A large experiment compared measures of how far an answer advances a polar QUD. A Bayes-factor-based measure beat KL divergence and entropy reduction. Both first-order and second-order beliefs help. The authors conclude that relevance intuitions are not purely epistemic, so factors beyond belief change are needed. — [DOI](https://doi.org/10.1162/OPMI.a.332) [read: abstract]
- Tsvilodub, Mulligan, Snider, Hawkins & Franke (2026), "Act or Clarify? Modeling Sensitivity to Uncertainty and Cost in Communication", CogSci 48. An expected-regret model predicts that people ask clarification questions when uncertainty is high and a wrong action is costly. Two experiments (linguistic responses; clarification vs. non-linguistic action) support a rational trade-off. — [arXiv 2602.02843](https://arxiv.org/abs/2602.02843); [eScholarship](https://escholarship.org/uc/item/5kb446j5) [snippet + abstract summary]
- Tsvilodub, Hawkins & Franke (2025), "Integrating Neural and Symbolic Components in a Model of Pragmatic Question-Answering", **SCiL 8**. This is a direct precedent for a Franke-coauthored SCiL paper. — [DOI](https://doi.org/10.7275/scil.3187) [listing]
- Tsvilodub, Franke, Hawkins & Goodman (2023), "Overinformative Question Answering by Humans and Machines", CogSci. — [arXiv](https://arxiv.org/abs/2305.07151) [listing]
- Grusdt, Liu & Franke (2023), "Testing the influence of QUDs on the occurrence of Conditional Perfection", ELM 2. — [DOI](https://doi.org/10.3765/elm.2.5413) [listing]
- Rohde, Hoek, Keshev & Franke (2022), "This Better Be Interesting: A Speaker's Decision to Speak Cues Listeners to Expect Informative Content", *Open Mind* 6. There were four forced-choice studies, three of them preregistered. Listeners predicted atypical content more often when it was announced rather than merely thought, unprompted rather than answering a question, and addressed to a large audience. The authors argue that comprehension models need expectations of informativeness "as one of several inferred speaker goals". — [DOI](http://dx.doi.org/10.1162/opmi_a_00058); [Semantic Scholar](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1162/opmi_a_00058?fields=title,abstract,authors,year,venue) [read: abstract]

**(iv) Quantity, vagueness, probability expressions (with van Tiel, Sauerland)**
- van Tiel, Franke & Sauerland (2021), "Probabilistic pragmatics explains gradience and focality in natural language quantification", *PNAS* 118(9). — [PNAS](https://www.pnas.org/content/118/9/e2005453118) [listing]
- van Tiel, Franke & Sauerland (2022), "Meaning and use in the expression of estimative probability", *Open Mind* 6. — [DOI](https://doi.org/10.1162/opmi_a_00066) [listing]
- van Tiel, Franke, Sauerland & Geelhand (2026), "Bespoke Probabilistic Modelling Reveals Subtle Effects of Autism on Pragmatic Optimisation in the Expression of Quantification", *Computational Brain & Behavior*. — [DOI](https://doi.org/10.1007/s42113-026-00274-y) [listing]
- Tsvilodub, van Tiel & Franke (2023), "The role of relevance, competence, and priors for scalar implicatures", ELM 2. — [DOI](https://doi.org/10.3765/elm.2.5375) [listing]
- Macuch Silva & Franke (2021), "Pragmatic prediction in the processing of referring expressions containing scalar quantifiers", *Frontiers in Psychology*. — [link](https://www.frontiersin.org/articles/10.3389/fpsyg.2021.662050/full) [listing]
- Tessler & Franke (2020), "Not unreasonable: Why two negatives don't make a positive", PsyArXiv. — [PsyArXiv](https://psyarxiv.com/tqjr2/) [listing]

**(v) Causal and conditional language (with Lassiter, Grusdt, Snider, Wang)**
- **Wang**, Lassiter & Franke (2026), "When Correlation means Causation: Pragmatic Factors modulate Causal Implicatures in Decision-Making Contexts", CogSci 48. — [eScholarship](https://escholarship.org/uc/item/8q26s1bh) [listing]
- Lassiter & Franke (2024), "The rationality of inferring causation from correlational language", CogSci. — [eScholarship](https://escholarship.org/uc/item/9p29w77n) [listing]
- Grusdt, Lassiter & Franke (2022), "Probabilistic modelling of rational communication with conditionals", *Semantics & Pragmatics* 15. — [DOI](https://doi.org/10.3765/sp.15.13) [listing]
- Snider & Franke (2025), "Modeling Uncertainty, Unawareness, and Underspecification among Structural Causal Models", Sinn und Bedeutung. The proposed "Causal Beliefs with Unawareness" model extends SCMs to represent unawareness as well as uncertainty. The abstract does not mention CG. — [SuB](https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/view/1289) [read: abstract]

**(vi) LLMs and pragmatics, and LLM-based cognitive modeling (with Tsvilodub, Carcassi, Hu)**
- Tsvilodub, Carcassi & Franke (2026, manuscript), "Computational models of pragmatic reasoning with flexible generation of meaning and expression alternatives". SAGE splits a model into LM *proposers* that generate alternatives, *evaluators*, and rule-based *selectors*. It is tested on referential expression generation, manner implicature and Gricean implicature. LM proposers produce useful alternatives, but LM evaluators "give intuitive judgments better than theoretical or formal ones". The paper also states: "Formal and computational models of pragmatics must therefore specify the sets of alternatives that interlocutors reason over." — [arXiv 2607.18443](https://arxiv.org/abs/2607.18443) [read: abstract]
- Tsvilodub, Klumpp, Mohammadpour, Hu & Franke (2026), "On Emergent Social World Models: Evidence for Functional Integration of Theory of Mind and Pragmatic Reasoning in Language Models", ACL 2026. It combines behavioural ToM evaluations with functional localization and reports "suggestive evidence" that ToM and pragmatics share mechanisms. — [arXiv 2602.10298](https://arxiv.org/abs/2602.10298) [read: abstract]
- Franke, Tsvilodub & Carcassi (2024), "Bayesian Statistical Modeling with Predictors from LLMs". LLMs "do not capture the variance in the human data at the item-level". Some ways of deriving condition-level predictions fit, others do not, and evaluation is highly sensitive to method choices. The authors doubt that LLMs are explanatory cognitive models; at best they are predictors of aggregate behaviour. — [arXiv 2406.09012](https://arxiv.org/abs/2406.09012) [read: abstract]
- Tsvilodub, Marty, Ramotowska, Romoli & Franke (2024), "Experimental Pragmatics with Machines: Testing LLM Predictions for the Inferences of Plain and Embedded Disjunctions", CogSci 46, pp. 3960–3967. Human paradigms were given to LLMs, and the best models largely track human judgments. — [arXiv 2405.05776](https://arxiv.org/abs/2405.05776) [snippet]
- Tsvilodub, **Wang**, Grosch & Franke (2024), "Predictions from language models for multiple-choice tasks are not robust under variation of scoring methods". — [arXiv](https://arxiv.org/pdf/2403.00998.pdf) [listing]
- Tsvilodub, Franke & Carcassi (2024), "Cognitive Modeling with Scaffolded LLMs: A Case Study of Referential Expression Generation". — [arXiv](https://arxiv.org/abs/2407.03805) [listing]
- Tsvilodub, Gandhi, Zhao, Fränken, Franke & Goodman (2025), "Non-literal Understanding of Number Words by Language Models", CogSci 47. — [eScholarship](https://escholarship.org/uc/item/08c3s3jt) [listing]
- 2026 manuscripts:
  - Tsvilodub, Waldis, Qiu, Linzen & Franke, "Bayesian Fine-tuning Yields Language Models that are as Bayesian as their Beliefs Allow" — [arXiv 2610.00679](https://arxiv.org/abs/2610.00679)
  - Tsvilodub, Höth, Franke, Deiseroth & Kauf, on abstention in reasoning models — [arXiv 2609.20846](https://arxiv.org/abs/2609.20846)
  - Mohammadpour & Franke, on small transformers tracking Bayesian evidence — [arXiv 2609.35161](https://arxiv.org/abs/2609.35161)
  - Adras, Tsvilodub, Franke & Butz, "Confirming Our Biases?" — [arXiv 2608.06977](https://arxiv.org/abs/2608.06977)
  - Source for all four: [homepage](https://michael-franke.github.io/heimseite/) [listing]
- Hu & Franke (2024, NeurIPS workshop), "Deep and shallow thinking in a single forward pass" — [OpenReview](https://openreview.net/forum?id=nHg1giMiOW). Hu, Lepori & Franke (2025), "Signatures of human-like processing in Transformer forward passes" — [arXiv](https://arxiv.org/pdf/2504.14107). Both [listing].

**(vii) Social reasoning, conventions, alignment, evolution**
- Hawkins, Franke, Frank, Smith, Griffiths & Goodman (2023), "From partners to populations: A hierarchical Bayesian account of coordination and convention", *Psychological Review* 130(4). This is multi-round, partner-specific common ground and conventions. — [arXiv 2104.05857](https://arxiv.org/abs/2104.05857) [listing]
- Achimova, Franke & Butz (2025), "The Alignment Model of Indirect Communication", *PLoS One* 20(5). The speaker trades informativity against social alignment with the listener's opinion. The data gave qualitative confirmation only, with "no formal quantitative fit". — [PLoS One](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0323839) [prior notes]
- Franke, Bohn & Fröhlich (2024), "Latent meaning representations in great-ape gestural communication", CogSci — [eScholarship](https://escholarship.org/uc/item/56c0m5t0). Imel, Futrell, Franke & Zaslavsky (2026 manuscript) on imitation dynamics and efficient vocabularies — [arXiv](https://arxiv.org/pdf/2603.15903). Ohmer et al. (2021–2022) on mutual exclusivity and emergent communication. All [listing].
- Older background: Schneider, Bade, Franke & Janczyk (2020), "Presuppositions of determiners are immediately used to disambiguate utterance meaning: A mouse-tracking study on the German language", *Psychological Research*. This is Franke's only 2020+ listed paper with "presupposition" in the title. — [Springer](https://link.springer.com/article/10.1007/s00426-020-01302-7) [listing]

### Inferences
- The center of gravity has moved from fitting classic RSA (2016–2021) to two things: (a) goal and ToM inference in QA and argumentation, and (b) LLMs as tools and as objects of study. A ja/bekanntlich paper fits best if it touches goal inference (strand ii/iii) and argumentation (strand i), since both are active and both include Hening.
- Franke co-authored papers in the SCiL 2025 and CogSci 2024–2026 proceedings. The planned route (SCiL qualitative prototype, then CogSci empirical test, then journal) follows how the group itself publishes.

### Gaps
- I could not verify a complete Google Scholar list. The homepage may omit talks, workshop abstracts and some co-authored papers, such as XPRAG or AMLaP abstracts.
- The full text of several 2025–2026 items (Act or Clarify, Experimental Pragmatics with Machines, SCiL 2025) was seen only at abstract or snippet level.

---

## Q2. Has Franke written about common ground, CG management, presupposition/accommodation, discourse particles or not-at-issue content? What does he say RSA lacks?

### Takeaway
I found no Franke publication on discourse particles. However, Franke's **largest current institutional commitment is about common ground**. He is deputy spokesperson of DFG CRC/SFB 1718 "Common Ground: Cognition – Grammar – Communication" (Tübingen, from Oct 2025). He co-leads its project **A1 "Probabilistic Reasoning about Common Ground"** with Todd Snider. A1 treats CG as *inferred* rather than given, aims for *minimal, resource-rational* models instead of infinitely nested beliefs, and asks whether hearers distinguish *sources or statuses* of CG information. The CRC's own announcement names *ja* and *doch* as example CG devices. This is the clearest reason he would want a ja/bekanntlich CG-RSA model.

### Cited Findings
**CRC 1718 (institutional context)**
- Homepage, "Current Projects and Grants": the "Common Ground (DFG Collaborative Research Center): co-speaker" entry. — [homepage](https://michael-franke.github.io/heimseite/) [read]
- CRC 1718 "Common Ground: Cognition – Grammar – Communication": spokesperson Britta Stolterfoht; deputy spokespersons James Griffiths and Michael Franke. The first phase covers (A) information heterogeneity and representation within the CG, (B) linguistic devices that update and manage the CG, and (C) communicative settings and agents' epistemic relations to the CG. Platforms RP1 (Theory) and RP2 (Methodology) span all areas. — [CRC page](https://uni-tuebingen.de/en/research/core-research/collaborative-research-centers/crc-common-ground/) [read]
- The first phase lasts 4 years and has 18 subprojects. The grammar area covers "linguistic devices that refer to common ground, such as discourse particles like *ja* and *doch*". The goal is "ein umfassenderes Modell des Common Grounds zu entwickeln". — [Faculty news, 08.11.2025](https://uni-tuebingen.de/en/fakultaeten/philosophische-fakultaet/fakultaet/aktuelles/newsfullview-aktuelles/article/common-ground-kognition-grammatik-kommunikation-neuer-sonderforschungsbereich-im-bereich-der-sprachwissenschaft) [read]
- The funding period is 01 Oct 2025 – 30 Jun 2029. — [Philosophische Fakultät listing](https://uni-tuebingen.de/de/23257) [snippet]
- Project roster, from the [projects page](https://uni-tuebingen.de/en/research/core-research/collaborative-research-centers/crc-common-ground/projects/) [read]:
  - A1 Franke & Snider, "Probabilistic Reasoning about Common Ground"
  - A3 Müller, "CG Make-Up: Attitudes and Types of Propositional Information"
  - A7 Bohn, Franke & Fröhlich, great-ape signalling
  - **B1 Axel-Tober & Stolterfoht, "Lexical Common Ground Management: Particles in Processing and Diachronic Development"**
  - B2 Menéndez Benito, Romance evidentials
  - B3 Hennecke & Mihatsch, Spanish mitigators and non-default CG updates
  - B5 Griffiths, reprise questions
  - C1 Kehl, Kramer & Winkler, polarized political discourse
  - **C3 Dang-Anh & Rapp, "Strategic Common Ground Updates: How Pragmatic Inferences are Used in Public Discourse"**
  - C4 Achimova & Jäger, irony
  - Ö Gese & Kramer, science communication
- B1 studies "discourse particles and focus particles" in non-default CG updates. It combines experimental work (self-paced reading) with diachronic studies, and asks whether pragmaticalization is "fueled by processing advantages" and whether particles play a role in perspective-taking. Researchers: Jennifer Hüge, Fabian Schlotterbeck; associated: Hannah Seemann. The page does not mention RSA or probabilistic modeling. A 2027 workshop is listed: "Zooming in on Modal Particles: Pragmatic Meaning and Function under the Microscope". — [B1 page](https://uni-tuebingen.de/en/research/core-research/collaborative-research-centers/crc-common-ground/projects/b1-axel-tober-stolterfoht) [read]

**Project A1 (Franke & Snider)**
- Aim: link "useful but unrealistic" CG models to models of human cognition. Starting points are resource-bounded rationality, dual-process accounts and formal models of inattentiveness, plus "minimal, resource-rational models". It also covers non-default reasoning, where agents revise their models after conflicting information. — [A1 page](https://uni-tuebingen.de/en/research/core-research/collaborative-research-centers/crc-common-ground/projects/a1-franke-snider) [read]
- A1 research questions:
  - Which mental or dispositional states do observers attribute to speakers, and which belief or commitment levels correlate with CG status?
  - **Do hearers treat all CG information equally, or do they distinguish sources or statuses of information?**
  - Methods: an attribution task, and a "recruitment task" on interpreting indirect answers to polar questions, both aimed at "a reliable diagnostic for CG status".
  - Staff: Amelie Rüeck, Ido Benbaji.
  - Source: [A1 page](https://uni-tuebingen.de/en/research/core-research/collaborative-research-centers/crc-common-ground/projects/a1-franke-snider) [read]
- A1 draws on "tenets from Relevance Theory": CG is "inferred, rather than as given (ex ante)". It argues that CG theories assuming infinitely nested beliefs are hard to see humans implementing. Amelie Rüeck's work focuses on probabilistic reasoning within RSA. A DFG GEPRIS entry exists, but the project number was given inconsistently in the snippet: 538184825 versus the URL ID 563269968. — [GEPRIS](https://gepris.dfg.de/gepris/projekt/563269968); [A1 page](https://uni-tuebingen.de/en/research/core-research/collaborative-research-centers/crc-common-ground/projects/a1-franke-snider) [snippet]
- A Tübingen-hosted workshop programme (file "A4-program-310826") lists a talk by **Rüeck, Snider & Franke, "Accessibility of At-Issue and Not-at-Issue Information in Common Ground"**. Only the title is known. — [search result, uni-tuebingen.de secured PDF](https://uni-tuebingen.de/securedl/sdl-eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpYXQiOjE3ODgzNDQ0MDgsImV4cCI6MTc4ODQzNDQwOCwidXNlciI6MCwiZ3JvdXBzIjpbMCwtMV0sImZpbGUiOiJmaWxlYWRtaW4vVW5pX1R1ZWJpbmdlbi9TRkIvU0ZCXzE3MTgvUERGcy9BNC1wcm9ncmFtLTMxMDgyNi5wZGYiLCJwYWdlIjoyOTc5NDJ9.nFXszsPv1sARwBi51_LZoTQhHVp53_IadxUuvxbALGI/A4-program-310826.pdf) [snippet; the direct URL returned 404]
- Todd Snider's background is at-issueness and propositional anaphora. His dissertation, *Anaphoric Reference to Propositions* (Cornell 2017), argues that at-issueness is neither necessary nor sufficient for anaphoric potential. Related: SuB 23, "Introducing propositional discourse referents"; SALT 2018 on appositives. — [Cornell eCommons](https://ecommons.cornell.edu/entities/publication/a8791e6a-0094-4fac-9e28-2a82f7f888f3); [SuB 23](https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/view/615); [CV](https://conf.ling.cornell.edu/tsnider/works/cv.pdf) [snippet]

**Discourse particles and presupposition**
- A targeted search found no Franke paper on *ja*, *doch* or discourse particles. Franke's 2020+ list has one presupposition paper: Schneider et al. 2020, on German determiners and mouse-tracking. — [homepage](https://michael-franke.github.io/heimseite/) [read]; [search](https://ub01.uni-tuebingen.de/xmlui/handle/10900/72738) (it returned only Franke & Jäger 2016, "Probabilistic pragmatics, or why Bayes' rule is probably important for pragmatics", ZfS 35)
- LaSTing (SPP 2556), which Franke coordinates, includes a "pragmatic test" project on how humans and LLMs interpret presuppositions. It describes presuppositions as introducing information indirectly into the common ground. — [LaSTing](https://www.lasting-spp.org/) [read]

**Stated limitations of RSA (problang web-book, Scontras, Tessler & Franke)**
- The "Summary and outlook" chapter says that, unless modeled explicitly, RSA assumes a cooperative speaker, **a shared prior (common ground)** and equal utterance costs. Deviating from the CG assumption "can capture situation-specific effects of prior knowledge". It lists as open: social goals beyond informativity, **incremental and supra-sentential processing (dialogue)**, interlocutor-specific knowledge via hierarchical models, and cross-cultural differences as different weights on model components. It warns against processing claims without explicit linking hypotheses. — [problang ch. 10](https://www.problang.org/chapters/10-summary.html) [read]
- The book has no chapter on presupposition, dialogue, CG or argumentation. Chapters cover QUD (ch. 3) and politeness/social goals (ch. 9), and there is a BDA appendix. — [problang.org](https://www.problang.org/) [read]
- Tsvilodub, Carcassi & Franke (2026) present hand-specified alternative sets as a bottleneck of formal pragmatic models. — [arXiv 2607.18443](https://arxiv.org/abs/2607.18443) [read: abstract]
- Warstadt, Agha & Franke (2026): relevance is "not purely epistemic". — [DOI](https://doi.org/10.1162/OPMI.a.332) [read: abstract]

### Inferences
- A1's open question (do hearers distinguish *sources or statuses* of CG information?) maps directly onto the ja/bekanntlich contrast. Roughly, *ja* marks shared by speaker and hearer, *bekanntlich* marks generally or publicly known, and *soviel ich weiß* marks speaker-only, hedged knowledge. A model in which listeners infer CG status and source from marker choice would read as an A1 contribution with a B1 phenomenon. That is a CRC-internal "bridge" project, which large collaborative grants typically value.
- *ja* is standardly analysed as contributing not-at-issue content. The Rüeck/Snider/Franke talk on at-issue vs. not-at-issue accessibility in CG suggests the A1 team is already working on that distinction. This raises both relevance and the risk of overlap. Hening should check with Franke what Rüeck is doing before fixing a scope.
- A1 prefers "minimal, resource-rational" models over infinitely nested beliefs. So Franke will likely favour a lean CG-RSA (a single-level CG-status variable with bounded recursion) over a full Stalnakerian or Anderson-style conversation-update system.

### Gaps
- The A1 work plan, its publications, and Rüeck's thesis topic are not public beyond the summary.
- The date and venue of the at-issue/not-at-issue talk are unverified. "310826" may mean 31 Aug 2026.
- I found no public talk or abstract by Franke specifically on discourse particles. Whether he has discussed *ja* in talks is unknown. Hening reports that Franke expressed interest privately, which is not verifiable from public sources.

---

## Q3. Franke's methodological stance on model evaluation

### Takeaway
Franke is a Bayesian data-analysis pluralist. His textbook describes three pillars: estimation, comparison and prediction. It calls Bayes factors "the flagship Bayesian method", and it treats prior and posterior predictive checks as model *checking* that is distinct from comparison. In recent papers the group uses LOO, posterior predictive p-values and BIC as needed. He co-authors purely qualitative-prediction models (Achimova et al. 2025), uses preregistration, and stresses explicit linking functions and sensitivity to analytic choices. A qualitative SCiL prototype is therefore acceptable to him. It will be judged on whether the model makes clear, contrastive qualitative predictions and on how they would be tested and linked to data later.

### Cited Findings
- *An Introduction to Data Analysis* (Franke's web-book):
  - The "three pillars" are parameter estimation, model comparison and prediction. "model comparison is often parasitic on prediction". There is "not necessarily unanimity about the best method or technique." — [I2DA §17.8](https://michael-franke.github.io/intro-data-analysis/Chap-05-02-models-three-pillars.html) [read]
  - Model comparison: "the pivotal criterion by which to compare models is how well a model explains the observed data", meaning P(D|M). Simpler models are preferred, all else equal. AIC "does not require (or ignores) a model's priors". Bayes factors are "the flagship Bayesian method for model comparison". Cross-validation is mentioned only in passing. — [I2DA ch. 10](https://michael-franke.github.io/intro-data-analysis/Chap-03-06-model-comparison.html) [read]
  - Bayesian prior and posterior predictive p-values check a single model, with no alternative. "Acing the test doesn't mean that there could not be much better models"; "Failing the test doesn't mean that we know of a better model (we may just have to do more thinking)." — [I2DA §17.4](https://michael-franke.github.io/intro-data-analysis/bayesian-p-values-model-checking.html) [read]
  - Bayesian testing uses either estimation or comparison, while frequentist p-values belong to the prediction pillar. — [I2DA §17.9](https://michael-franke.github.io/intro-data-analysis/testing-hypotheses-by-estimation-comparison-model-checking.html) [read]
- RSA tutorial (Scontras, Tessler & Franke 2021):
  - It calls BDA "the gold-standard" and presents Bayes factors as the main RSA comparison tool because they penalize complexity through the prior.
  - It insists on "articulating a linking function", for example ordinal or logit links for ratings, rather than reading ratings as model probabilities.
  - It notes the α vs. recursion-depth unidentifiability.
  - Source: [arXiv 2105.09867](https://arxiv.org/abs/2105.09867) [prior notes]
- Problang ch. 10 calls models "tools" that can support conceptual arguments or quantitative predictions. Testing can use BDA, including criticism of where a model fails. — [problang ch. 10](https://www.problang.org/chapters/10-summary.html) [read]
- Recent practice:
  - Carcassi, Wang, Cummins & Franke (2026) used PSIS-LOO plus a posterior predictive p — [eScholarship](https://escholarship.org/uc/item/2bq1d71z) [prior notes]
  - Fang et al. (2026) used BIC — [eScholarship](https://escholarship.org/uc/item/5804m2tm) [prior notes]
  - Rohde et al. (2022) preregistered 3 of 4 studies — [Semantic Scholar](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1162/opmi_a_00058?fields=title,abstract,authors,year,venue) [read: abstract]
  - Franke & Degen (2016) used Bayes factors and individual-level mixture models — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4858259/) [prior notes]
- Achimova, Franke & Butz (2025, *PLoS One*) published a model with three experiments giving "qualitative confirmation only", with "no formal quantitative fit". This shows Franke co-signs qualitative-prediction modeling papers. — [PLoS One](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0323839) [prior notes]
- Franke cares about analytic robustness:
  - Coretta, …, Franke, …, Roettger (2023), "Multidimensional Signals and Analytic Flexibility", *AMPPS* — [DOI](https://doi.org/10.1177/25152459231162567) [listing]
  - Tsvilodub, Wang, Grosch & Franke (2024), LLM predictions "not robust under variation of scoring methods" — [arXiv](https://arxiv.org/pdf/2403.00998.pdf) [listing]
  - Franke, Tsvilodub & Carcassi (2024), "highly sensitive to seemingly minor methodological choices" — [arXiv 2406.09012](https://arxiv.org/abs/2406.09012) [read: abstract]
- "Theory-driven" and "bespoke" modelling are recurring labels:
  - Franke & Bergen (2020), "Theory-driven statistical modeling for semantics and pragmatics: A case study on grammatically generated implicature readings", *Language* 96(2) — [MUSE](https://muse.jhu.edu/article/757642) [listing; full text blocked]
  - van Tiel et al. (2026), "Bespoke probabilistic modelling…" — [DOI](https://doi.org/10.1007/s42113-026-00274-y) [listing]

### Inferences
- For a SCiL qualitative prototype, Franke's own criteria (problang ch. 10; I2DA §17.4) imply the following:
  1. State the qualitative predictions as contrasts that competing models disagree on, for example "goal-strength inference equal for ja/bekanntlich, adoption lower for bekanntlich". This addresses "failing the test doesn't mean we know of a better model".
  2. Show prior-predictive behaviour across parameter ranges (qualitative robustness), not hand-picked parameter settings.
  3. Spell out the linking function to slider or rating data for the later CogSci test.
- The project's leave-one-topic-out null (the RSA listener adds nothing over per-marker offsets) is the kind of honest model-criticism result Franke publishes (compare Fang et al. 2026). Framed as model criticism, it motivates a CG-structured model rather than counting against the project. Expect him to ask for comparison by Bayes factors or LOO against the offsets baseline, with an explicit linking function.

### Gaps
- I could not read Franke & Bergen (2020) or Franke (2016) "Task types, link functions & probabilistic modeling". I found no explicit Franke statement preferring Bayes factors over LOO, or the reverse, for RSA. Practice suggests pragmatic pluralism.
- I found no Franke-authored methods paper specifically on model criticism or posterior predictive checks for RSA.

---

## Q4. Group members, collaborators, projects and grants relevant to argumentation, persuasion and CG

### Takeaway
The core collaborators relevant to a ja/bekanntlich CG-RSA project are:
- Polina Tsvilodub (QA, LLMs, alternatives)
- Fausto Carcassi (argumentative RSA, politeness, SAGE)
- Todd Snider and Amelie Rüeck (CRC A1, at-issueness)
- Chris Cummins (argumentation)
- Robert Hawkins with K. Fang, R. Guan and C. M. Wu (vigilance, QA, conventions)
- Daniel Lassiter (causal implicature, with Hening)
- Bob van Tiel (quantity)
- Alexandra Achimova and Martin Butz (alignment, irony in CRC C4)

The funding contexts are CRC 1718 (CG, A1), DFG SPP 2556 LaSTing (LLMs), and a VW Momentum grant on understanding LLMs. I found no specific grant on argumentation or persuasion.

### Cited Findings
- Grants listed on the homepage:
  - LaSTing (DFG Priority Area), with Franke as coordinator
  - CRC Common Ground, with Franke as co-speaker
  - Source: [homepage](https://michael-franke.github.io/heimseite/) [read]
- LaSTing = SPP 2556, "Robust Assessment & Safe Applicability of Language Modeling: Foundations for a New Field of Language Science & Technology". Coordination is in Tübingen, and the site lists Franke as "Project Director". Projects include:
  - "pragmatic test" (presuppositions in humans and LLMs)
  - "Unreal engines" (Gricean speaker meaning as Bayesian inference)
  - a project on learning linguistic inferences
  - "Moral Hallucinations" (argument structure of LLM moral reasoning)
  - Source: [lasting-spp.org](https://www.lasting-spp.org/) [read]
- VW Foundation Momentum grant: about €920,000 over 4 years for "Understanding of, and Explanations with, Large Language Models" (news, 29.05.2024). It is linked to the Tübingen ML Cluster of Excellence and funds postdoc/junior-group-leader and PhD positions. — [attempto online](https://uni-tuebingen.de/universitaet/aktuelles-und-publikationen/attempto-online/forschung/newsfullview-attempto-forschung/article/momentum-foerderung-fuer-linguist-michael-franke/) [snippet]
- Franke is PI of CRC 1718 A1 (with Snider; staff Rüeck, Benbaji) and A7 (with Bohn and Fröhlich). — [CRC projects](https://uni-tuebingen.de/en/research/core-research/collaborative-research-centers/crc-common-ground/projects/) [read]; [A1](https://uni-tuebingen.de/en/research/core-research/collaborative-research-centers/crc-common-ground/projects/a1-franke-snider) [read]
- Co-author frequencies on the 2020–2026 list:
  - Tsvilodub: the most frequent (≈15 items, QA/LLMs/SAGE)
  - Carcassi: 2023, 2024, 2026 items
  - Hawkins: 2023 *Psych Rev*, 2023 CogSci, 2025 SCiL, 2025 *Phil Trans*, 2026 CogSci ×2
  - Cummins: 2021, 2024, 2026
  - Lassiter: 2022, 2024, 2026
  - van Tiel and Sauerland: 2021, 2022, 2023, 2026
  - Snider: 2025 SuB, 2026 CogSci
  - Hu: 2024, 2025, 2026
  - Achimova and Butz: 2025, 2026 manuscript
  - Hening Wang: 2024 arXiv, 2026 CogSci ×2
  - Source: [homepage](https://michael-franke.github.io/heimseite/) [read; counts are my tally from the list]
- CRC neighbours with relevant topics:
  - B1 particles: Axel-Tober, Stolterfoht, Schlotterbeck
  - C3 strategic CG updates in public discourse: Dang-Anh, Rapp
  - C1 polarized political discourse
  - C4 irony: Achimova, Jäger
  - Source: [CRC projects](https://uni-tuebingen.de/en/research/core-research/collaborative-research-centers/crc-common-ground/projects/) [read]

### Inferences
- The co-author network shows two natural venues for the paper. One is the argumentation line (Carcassi and Cummins, with Hening as co-author). The other is the Tsvilodub/Hawkins goal-inference line, which uses QA, vigilance and "speaker goals". Snider is the natural third author for the CG and at-issueness side.
- No dedicated argumentation or persuasion grant was found. Argumentative RSA appears to run without project funding. CRC A1 (CG) and LaSTing (LLMs) are where Franke's funded time goes, so a CG framing is strategically better aligned than a pure argumentation framing.

### Gaps
- The full lab roster on the People page was not retrieved.
- Funding periods for LaSTing were not stated on the page.
- Whether any CRC project, for example C3, explicitly models argumentation or persuasion is unknown; only titles were seen.

---

## Q5. Which framing of a ja/bekanntlich CG-RSA paper connects best to Franke's program?

### Takeaway
The best fit is a hybrid: **(c) "why assert what is already known?" posed as a rational-communication puzzle, solved with (a) an argumentative/goal-oriented RSA whose alternatives differ in claimed CG source and status**. It would be tested with (b)-style goal inference and evaluated as A1-style "CG is inferred, not given". (d) works as a secondary module, with LLM-generated alternatives or an LLM baseline, but should not be the main claim. Franke is openly sceptical of LLMs as explanatory models. (e) fits his stated agenda (dialogue is listed as open) but conflicts with A1's "minimal model" stance and is better kept for the journal stage.

### Cited Findings (evidence per framing)
**(a) Argumentative RSA extended with CG-management alternatives: strong fit**
- Carcassi, Wang, Cummins & Franke (2026) give the β-weighted informativity + argstr utility. They found LR-argstr not best, and they named QUD-augmented RSA as the next step. — [eScholarship](https://escholarship.org/uc/item/2bq1d71z) [prior notes]
- Cummins & Franke (2021) leave listener-side argumentative interpretation informal, with no recursive L1. This is an open slot the ja/bekanntlich comprehension data can fill. — [Frontiers](https://doi.org/10.3389/fcomm.2021.662027) [prior notes]
- Tsvilodub, Carcassi & Franke (2026) call alternative specification a central problem. CG markers are a clean case of same-truth-conditions alternatives (bare / ja / bekanntlich / soviel ich weiß) that differ only in CG status. — [arXiv 2607.18443](https://arxiv.org/abs/2607.18443) [read: abstract]

**(b) Vigilant listener inferring speaker type from CG marking: good fit, but must engage the null**
- Fang et al. (2025, 2026) give a formal vigilant L1 over (state, goal). Their human listeners showed low sensitivity, and the listener models were hard to distinguish. — [eScholarship 2026](https://escholarship.org/uc/item/5804m2tm) [prior notes]
- Hawkins et al. (2025, PRIOR-PQ) and Rohde et al. (2022) both make *speaker-goal inference* the key explanatory step. — [DOI](https://doi.org/10.1098/rstb.2023.0505); [DOI](http://dx.doi.org/10.1162/opmi_a_00058) [read: abstracts]
- A1 asks which "mental or dispositional states" observers attribute to speakers. — [A1](https://uni-tuebingen.de/en/research/core-research/collaborative-research-centers/crc-common-ground/projects/a1-franke-snider) [read]

**(c) "Why assert what is already known?" as a rationality puzzle: strong fit and theoretically central**
- Warstadt, Agha & Franke (2026): epistemic relevance is best captured by a Bayes-factor measure, yet relevance intuitions "are not purely epistemic". A purely epistemic measure assigns about zero relevance to content already in CG. Explaining why *ja p* is still felicitous and persuasive therefore directly needs the "beyond belief change" factors this paper calls for. — [DOI](https://doi.org/10.1162/OPMI.a.332) [read: abstract]
- Rohde et al. (2022): the very decision to speak signals that content is informative. Saying something marked as already known is the inverse case and invites an alternative goal inference. — [DOI](http://dx.doi.org/10.1162/opmi_a_00058) [read: abstract]
- A1 builds on Relevance Theory and treats CG as inferred. — [A1](https://uni-tuebingen.de/en/research/core-research/collaborative-research-centers/crc-common-ground/projects/a1-franke-snider) [read]

**(d) LLM vs. human interpretation of CG markers: fits Franke's funding, but as a main frame it clashes with his stated scepticism**
- The LLM portfolio is very large: LaSTing, VW Momentum, ACL 2026, CogSci 2024 "Experimental Pragmatics with Machines", PRIOR-PQ vs. LLMs. — [LaSTing](https://www.lasting-spp.org/); [arXiv 2405.05776](https://arxiv.org/abs/2405.05776); [arXiv 2602.10298](https://arxiv.org/abs/2602.10298)
- Franke, Tsvilodub & Carcassi (2024): LLMs fail at item level, and their status as explanatory models is doubted. — [arXiv 2406.09012](https://arxiv.org/abs/2406.09012) [read: abstract]
- SAGE (2026) shows the use Franke endorses: LMs as *proposers* inside a symbolic model. — [arXiv 2607.18443](https://arxiv.org/abs/2607.18443) [read: abstract]

**(e) Multi-turn CG update (Anderson-style): agenda fit, stance tension**
- Problang lists "supra-sentential processing (dialogue)" and interlocutor-specific hierarchical knowledge as open extensions. — [problang ch. 10](https://www.problang.org/chapters/10-summary.html) [read]
- Hawkins et al. (2023) model multi-round, partner-specific CG. Fang et al. (2025) simulate 60-round vigilance learning. "Act or Clarify" (2026) models clarification moves. — [arXiv 2104.05857](https://arxiv.org/abs/2104.05857); [arXiv 2602.02843](https://arxiv.org/abs/2602.02843)
- A1, however, explicitly favours "minimal, resource-rational models" over idealized nested-belief CG. — [A1](https://uni-tuebingen.de/en/research/core-research/collaborative-research-centers/crc-common-ground/projects/a1-franke-snider) [read]

### Inferences
- **Recommended pitch:** "Consensus markers are a test case for *probabilistic reasoning about CG*. Listeners infer the CG status and source a speaker claims, and the speaker's goal. Marking p as already known is non-informative on the epistemic dimension. Its effect therefore has to run through goal and argumentative inference, which explains why ja and bekanntlich raise inferred goal strength equally (vs. soviel ich weiß). Bekanntlich's public or community-source claim invites an extra vigilance or reactance step that lowers adoption."
  - This combines (c)+(a)+(b).
  - It answers A1's "sources/statuses" question.
  - It extends Carcassi et al.'s argstr to CG-status alternatives.
  - It speaks to Warstadt et al.'s "relevance is not purely epistemic".
- **Ranking for Franke's interest** (inferred): (c) ≈ (a) > (b) > (e) > (d).
  - (b) is valuable as the comprehension-side model, but the Fang et al. nulls mean it should be framed as a test of whether listeners discount, not as an assumption.
  - (d) is best kept as an add-on, for example LLM-proposed alternatives via SAGE or an LLM baseline for the CogSci study, which would also connect to LaSTing.
- **Positioning to avoid friction:**
  - Present the work as an A1×B1 bridge, combining A1's probabilistic CG inference with B1's particle phenomena. B1 has no modeling component, so the project adds rather than duplicates.
  - Clarify scope with Rüeck/Snider's at-issue vs. not-at-issue CG work.
  - A 2027 B1 workshop on modal particles is a natural venue.
- **Evaluation expectations:**
  - SCiL: qualitative contrasts plus prior-predictive robustness.
  - CogSci: an explicit linking function, comparison against the per-marker-offset baseline by LOO or Bayes factors, and posterior predictive checks. This mirrors Carcassi et al. 2026 and Fang et al. 2026 practice.

### Gaps
- I have no public evidence of what exactly Franke said about ja/bekanntlich. The ranking above is inferred from his publications and project descriptions.
- I did not verify whether Kaufmann & Kaufmann's "why assert known content" puzzle has been cited by Franke. No Franke source on it was found.
- I did not check whether any 2026 CRC 1718 output, for example from B1 or C3, already proposes an RSA treatment of *ja*/*doch*.
