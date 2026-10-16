# RSA models of common-ground management, presupposition/projection and discourse update: how they could be adapted to German consensus markers (ja / bekanntlich / soviel ich weiß)

Notes compiled 2026-10-16. "Verified" means I read the claim in the primary PDF: Qing et al. 2016, Anderson 2021, Scontras & Tonhauser 2025, Warstadt 2022, Pan & Degen 2023 and Degen & Tonhauser 2025 were all read in full or in the relevant sections. "Search summary" means the claim comes from abstracts or search snippets, not the full text. Everything under "Inferences" is my own reasoning, not a claim made by the sources.

---

## Q1. Qing, Goodman & Lassiter (2016): model structure, latent variables, alternatives, semantics, data fit, code

### Takeaway
The pragmatic listener in Qing et al. jointly infers two things: the world state w, and the context set C that the speaker assumed (the speaker's model of the common ground). The QUD is not inferred. It is given as an observed argument. The utterance meanings are plain truth-conditional sets of worlds with no presuppositional semantics. Projection only appears when two extra ingredients are present: a structured, non-uniform prior over context sets, and a non-maximal QUD. The paper fits no data. It contains no code link, and problang.org has no chapter on the model.

### Cited Findings
- **Full citation.** Qing, C., Goodman, N. D., & Lassiter, D. (2016). A rational speech-act model of projective content. *Proceedings of the 38th Annual Conference of the Cognitive Science Society*, pp. 1110–1115. — [eScholarship](https://escholarship.org/uc/item/0vf8t36v); [cocolab PDF](https://cocolab.stanford.edu/papers/QingGoodmanLassiter2016-Cogsci.pdf)
- **Goal (verified).** The abstract describes "a probabilistic model of language understanding in which the listener jointly infers the world state and what common ground the speaker has assumed." It models the projection of change-of-state verbs under negation ("John didn't stop smoking"). — [Qing et al. 2016](https://escholarship.org/uc/item/0vf8t36v)
- **Worlds (verified).** w = (smoked in past?, smokes now?). This gives four worlds, U = {(T,T),(T,F),(F,T),(F,F)}, with a uniform prior Pr(w) = 1/4. — [Qing et al. 2016](https://cocolab.stanford.edu/papers/QingGoodmanLassiter2016-Cogsci.pdf)
- **Alternatives (verified).** There are six positive utterances: "John smokes" {(T,T),(F,T)}, "John smoked" {(T,T),(T,F)}, "John has always smoked" {(T,T)}, "John stopped smoking" {(T,F)}, "John started smoking" {(F,T)}, "John has never smoked" {(F,F)}. The set also contains their negations and a **null utterance** "" (say nothing), which is always true. — [Qing et al. 2016](https://cocolab.stanford.edu/papers/QingGoodmanLassiter2016-Cogsci.pdf)
- **Literal semantics (verified).** The model uses standard truth-conditional denotations, and negation is the set complement U − ⟦u⟧. Nothing presuppositional is encoded. The paper presents this as a pragmatic approach: projection arises "without any special semantic treatment of projective content." — [Qing et al. 2016](https://escholarship.org/uc/item/0vf8t36v)
- **Utterance prior / cost (verified).** Pr(u) ∝ 2^(−#content-words(u)); negation and auxiliaries are not counted as content words. — [Qing et al. 2016](https://cocolab.stanford.edu/papers/QingGoodmanLassiter2016-Cogsci.pdf)
- **QUD (verified).** A QUD is a function from worlds to answers, i.e. a partition. Examples are QUDmax (identity), QUDnow, QUDpast, QUDchange, QUDalways, QUDstop, QUDstart and QUDnever. A footnote says that "QUDs are just partitions and not presuppositional." — [Qing et al. 2016](https://cocolab.stanford.edu/papers/QingGoodmanLassiter2016-Cogsci.pdf)
- **Final model equations (verified).**
  - L0(Q(w) | u, C, Q) ∝ Σ_{w′ ∈ C ∩ ⟦u⟧} δ_{Q(w)=Q(w′)} · Pr(w′)
  - S(u | w, C, Q) ∝ Pr(u) · L0(Q(w) | u, C, Q)^α
  - L(w, C | u, Q) ∝ Pr(w) · Pr(C) · S(u | w, C, Q)
  - The listener observes Q, so Q is not a latent variable. α = 6, and the authors say the qualitative predictions do not depend on this value. — [Qing et al. 2016](https://cocolab.stanford.edu/papers/QingGoodmanLassiter2016-Cogsci.pdf)
- **Context sets (verified).** A context set C is any non-empty subset of U, so there are 2⁴ − 1 = 15 context sets. The paper tests two priors.
  - (i) Uniform, Pr(C) ∝ 1.
  - (ii) A "CG prior", Pr(C) ∝ Σ_{CG ⊆ Obs} P(CG) · δ_{C = ∩CG}. Here each "natural observation" about John's past and present smoking enters the CG independently with probability .4, and 5% noise is added so that every non-empty C has some prior mass. Under this prior an unnatural context set such as *change* gets low probability. — [Qing et al. 2016](https://cocolab.stanford.edu/papers/QingGoodmanLassiter2016-Cogsci.pdf)
- **Incremental results (verified).**
  - Standard RSA (no CG, QUDmax) predicts a uniform distribution over the three worlds compatible with "John didn't stop smoking", so there is no projection.
  - A uniform prior over context sets with QUDmax still gives no projection.
  - The CG prior with QUDmax makes (F,T) unlikely, but (T,T) and (F,F) tie.
  - The CG prior with QUDnow makes (T,T) with context set *+past* the single most likely outcome. That is the projection pattern. It works because the context set *−now* already answers QUDnow, so a speaker assuming −now would not need to say anything. — [Qing et al. 2016](https://cocolab.stanford.edu/papers/QingGoodmanLassiter2016-Cogsci.pdf)
- **QUD sensitivity (verified).** Under QUDalways the utterance implies "always smoked". Under QUDnever it implies "never smoked". Under QUDstop or QUDchange, P(smoked in past) is about .5. The authors say this fits Simons et al.'s claim that only not-at-issue content projects. — [Qing et al. 2016](https://cocolab.stanford.edu/papers/QingGoodmanLassiter2016-Cogsci.pdf)
- **Infelicity prediction (verified).** The speaker model predicts that "John did not stop smoking" is very unlikely as an answer to QUDnow, because simpler alternatives exist. The authors say this explains why the indirect answer sounds odd. — [Qing et al. 2016](https://cocolab.stanford.edu/papers/QingGoodmanLassiter2016-Cogsci.pdf)
- **No data fit (verified twice).**
  - The conclusion only promises "concrete quantitative predictions that we plan to test experimentally." — [Qing et al. 2016](https://cocolab.stanford.edu/papers/QingGoodmanLassiter2016-Cogsci.pdf)
  - Scontras & Tonhauser describe Qing et al. as authors "who did not evaluate the predictions of their model against human data." — [Scontras & Tonhauser 2025](https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/download/1286/1239/2114)
- **Code (verified absence).** The paper has no repository link.
  - The problang.org table of contents has chapters on QUD inference (ch. 3), lexical uncertainty (ch. 8) and politeness (ch. 9), but no chapter on presupposition or projection. — [problang.org](https://www.problang.org/)
  - The nearest runnable re-implementation is in the Scontras & Tonhauser repository. Its model variants include "1-original-model", "1a-original-more-alternatives" and "1b-original-with-maxQUD", and the paper says the repo contains "the models presented in Sections 3 and 4." — [Scontras & Tonhauser 2025](https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/download/1286/1239/2114); repo [github.com/judith-tonhauser/SuB29-Scontras-Tonhauser](https://github.com/judith-tonhauser/SuB29-Scontras-Tonhauser)
- **Later readings of the model (verified).**
  - Anderson (2021) says Qing et al. treat the CG as "a set of worlds whose members can vary", so that "the posterior distribution over the Common Ground represents uncertainty over its membership, not over the probabilities of each world." — [Anderson 2021](https://aclanthology.org/2021.scil-1.22.pdf)
  - Scontras & Tonhauser rename C to the speaker's "private assumptions A", "because the pragmatic listener does not know which A is assumed." — [Scontras & Tonhauser 2025](https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/download/1286/1239/2114)

### Inferences
- **The latent variable is a speaker-side belief about what is shared.** The core latent variable is "what the speaker took to be shared", not an objective CG. This is the right kind of variable for consensus markers. *ja* / *bekanntlich* plausibly encode the speaker's claim that p ∈ C_S (or, for *bekanntlich*, that p is known in the wider community). The listener has to reconcile that claim with their own view of the CG, which is what the pragmatic-controversy manipulation sets up.
- **The direction of explanation is reversed for consensus markers.** Qing et al. *derive* the "taken-for-granted" inference from neutral truth conditions plus informativity pressure. *ja* and *bekanntlich* *conventionally* signal shared or known status. A direct port would therefore have to add a use-conditional meaning: for example, *ja p* is usable only when the speaker's assumed C entails p, or entails that p is uncontroversial. L1 would then invert this felicity condition together with the speaker's goal. The useful machinery to borrow is joint inference over (w, C) and the null-utterance and cost structure, not the projection derivation itself.
- **The combinatorics do not scale to a fine grid.** With |W| worlds there are 2^|W| − 1 context sets. Qing et al. needed a structured "observations" prior to keep the problem tractable and plausible. For consensus markers, C would have to be built from a handful of propositions, e.g. {p ∈ CG?, p contested?, speaker has evidence?}. It should not be a power set over the current 3D (pc_prop, pc_prag, g) grid.
- **The model says nothing about speaker goals or adoption.** It only produces posteriors over w and C. Predicting goal strength or adoption ratings would require an added goal variable in the speaker utility (see Q4) and a link from the posterior to the action.

### Gaps
- I did not find the WebPPL source the authors used for the 2016 paper, if it was ever released. Ciyang Qing's personal pages were not checked.
- I did not systematically go through Google Scholar's "cited by" list for Qing et al. 2016, which I could not access. The citing work listed in Q3 comes from the reference lists of Degen & Tonhauser 2025 and Scontras & Tonhauser 2025, plus targeted searches.

---

## Q2. Anderson (2021): the "conversation update system" for RSA

### Takeaway
Anderson keeps separate distributions for the CG and for each participant's private beliefs, and runs RSA turn by turn. The CG is a *distribution* over worlds that replaces the RSA world prior. After each turn the CG, and optionally the listener's beliefs, are moved toward the L1 posterior by a learning rate. The paper is a simulation proposal only. It has no empirical evaluation, no fitted data and no code link. Its main value for consensus markers is conceptual. It separates "accepted into the CG" from "privately believed" (i.e. adoption). It has speaker-side and listener-side CG copies that can diverge. And it has a free skepticism (learning-rate) parameter.

### Cited Findings
- **Full citation.** Anderson, C. J. (2021). Tell me everything you know: A conversation update system for the Rational Speech Acts framework. *Proceedings of the Society for Computation in Linguistics (SCiL) 2021*, pp. 244–253. DOI 10.7275/j6z3-9k74. — [ACL Anthology](https://aclanthology.org/2021.scil-1.22/)
- **Motivation (verified).** RSA "has rarely been used to model more than a single conversation turn". The paper takes up three issues: how to model the CG, how to update the CG and participants' beliefs, and how to sample observations. — [Anderson 2021](https://aclanthology.org/2021.scil-1.22.pdf)
- **How the CG is represented (verified).**
  - "I model the Common Ground as a distribution over worlds reflecting the state of the conversation". Each individual knowledge state is also a distribution over worlds.
  - The CG is substituted for the world prior, so the system "can be easily adapted to any existing RSA model."
  - This differs deliberately from Qing et al.'s set-valued CG, and it relaxes the assumption that the world set only shrinks. — [Anderson 2021](https://aclanthology.org/2021.scil-1.22.pdf)
- **Desiderata (verified).**
  - The entropy of the CG should fall over a successful conversation.
  - The CG "should resist contradictions."
  - Participants' beliefs should converge, but "listeners should be less willing to believe claims when they contradict their own beliefs." — [Anderson 2021](https://aclanthology.org/2021.scil-1.22.pdf)
- **Algorithm (verified).**
  - Initialise Bel_A, Bel_B and CG = Uniform.
  - Loop:
    - obs = sample(Bel_S)
    - u = PragSpeak(obs, CG)
    - posteriors = PragList(u, CG)
    - CG = UpdateCG(posteriors, CG, lr)
    - swap speaker and listener
  - The update "increment[s] the prior probabilities with the posteriors from the Pragmatic Listener, discounted by a learning rate." The demonstrations use lr = 0.2. — [Anderson 2021](https://aclanthology.org/2021.scil-1.22.pdf)
- **Shared vs approximate CG (verified).**
  - In the *Shared CG* model, L0 is p(w|u) ∝ ⟦u⟧_w · CG(w) and L1 is p(w|u) ∝ PragSpeak(u,w) · CG(w).
  - The *Approximate CG* model gives the speaker and the listener separate copies (CG_S, CG_L). The listener's L1 uses their own beliefs B_L as the prior. This lets divergence arise "when the listener's prior beliefs differ from the Common Ground." — [Anderson 2021](https://aclanthology.org/2021.scil-1.22.pdf)
- **Belief update and skepticism (verified).**
  - The listener updates private beliefs from the posterior, discounted by a learning rate. The speaker does not update.
  - "Listeners sometimes accept an assertion while privately disagreeing. A lower learning rate for belief updates models this."
  - A "skeptical listener" is simulated with a listener lr of 0.05.
  - In entropy-based updating, uncertain listeners learn more. — [Anderson 2021](https://aclanthology.org/2021.scil-1.22.pdf)
- **Observation selection (verified).** Three sampling schemes are compared, with known failure modes.
  - *Weighted sampling* from beliefs. If the speaker has no strong beliefs, the CG flip-flops.
  - *Thresholded sampling* plus a **null utterance**, which lets non-committal speakers pass.
  - *Difference-based sampling*. This weights worlds by the "largest (positive) difference in probability between the speaker's beliefs and the Common Ground". In its naive form, non-committal speakers end up actively selecting contradictions. — [Anderson 2021](https://aclanthology.org/2021.scil-1.22.pdf)
- **Domain and evaluation (verified).**
  - All demonstrations are simulations over four worlds from the MutualFriends dataset (He et al. 2017): Ina, Katie, Nancy and Sally, each a tuple of major, student status and indoor/outdoor preference.
  - No human data are fit, and the paper reports no quantitative evaluation. — [Anderson 2021](https://aclanthology.org/2021.scil-1.22.pdf)
- **Self-identified limitation (verified).**
  - The RSA speaker's goal of describing a single world "is too narrow of an objective for multi-turn conversations". Speakers "should instead select utterances based on their utility in minimizing the Common Ground's entropy."
  - Alternatively, under a perspective-alignment goal, speakers should minimize the KL divergence between the CG and their own beliefs.
  - Footnote 5 says that the speaker communicating a whole world is "equivalent to assuming a maximal Question Under Discussion" (citing Qing et al.). — [Anderson 2021](https://aclanthology.org/2021.scil-1.22.pdf)
- **Code (verified absence).** The paper text contains no repository URL. — [Anderson 2021](https://aclanthology.org/2021.scil-1.22.pdf)
- **Related earlier work.** Anderson & Dillon (2019, SCiL) bring the perspective holder into RSA as a reasoning variable ("Guess who's coming (and who's going)"). I did not read the full text. — [ACL Anthology W19-0119](https://aclanthology.org/W19-0119.pdf)

### Inferences
- **Separating CG update from belief update lines up with the comprehension DVs.**
  - "Speaker's goal strength" is an inference about the speaker.
  - "My likelihood of adopting the action" is a private belief or action update, which corresponds to Bel_L in Anderson's terms rather than CG_L.
  - In this framing, consensus markers mainly act on CG_L: they push p toward "already shared". Adoption is a separate, skepticism-gated update. A constant-only fit for adoption is therefore not surprising if the effective learning rate on private beliefs is near zero or varies across participants.
- **The CG_S vs CG_L split is the natural home for pragmatic controversy.** In a high-pragmatic-controversy context the listener's CG_L does not contain p, or contains its contestation. *ja p* asserts something about CG_S. The mismatch is informative about the speaker: either they misjudge the CG, or they are strategically presenting p as shared. Anderson's system, however, only *represents* the mismatch. It has no inference about why the speaker's CG differs, and no speaker-goal variable.
- **There is no empirical anchor and the learning rate is free.** Adopting Anderson's update rule would bring in a free parameter, the learning rate or skepticism, which is only weakly identifiable from a single-turn slider rating.

### Gaps
- I found no follow-up by Anderson, or by others citing Anderson 2021, that fits this system to human data. My search was not exhaustive, and I could not see Google Scholar's "cited by" list.

---

## Q3. Other RSA / probabilistic-pragmatics models of CG, presupposition, projection, accommodation and QUD inference (2012–2026)

### Takeaway
The Qing-style "infer the speaker's private assumptions" architecture has been developed in three directions:
- Warstadt 2022: accommodation as utility rationalization.
- Scontras & Tonhauser 2025: projection from *know*, fit qualitatively to two experiments.
- Pan & Degen 2023: projection from interrogatives, with a speaker distribution reverse-engineered from data.

Experimental work by Degen & Tonhauser and by Grove & White sets the targets these models must hit. The 2025 review by Degen & Tonhauser concludes that no analysis, RSA included, captures by-predicate variation. In every one of these models the listener infers world state, the speaker's assumptions or beliefs, and sometimes the QUD. None infers speaker goals or predicts listener actions.

### Cited Findings

**Warstadt (2022): accommodation as reasoning about utterance utility**
- **Citation.** Warstadt, A. (2022). Presupposition triggering reflects pragmatic reasoning about utterance utility. *Proceedings of the 23rd Amsterdam Colloquium*. The page range differs between sources: 451–458 per the journal page and search summary, 444–451 per the reference list of Scontras & Tonhauser 2025. — [openjournals PAC](https://platform.openjournals.nl/PAC/article/view/21758); [EasyChair preprint](https://easychair.org/publications/preprint/WZwz8)
- **Core idea (verified).** "a listener is more likely to accommodate a proposition p in circumstances where the speaker's utterance has higher utility if p is in the common ground." Speakers and listeners "necessarily have separate models of the common ground", and the listener reasons "about what the speaker's model of common ground might have looked like". — [Warstadt 2022](https://easychair.org/publications/preprint/WZwz8)
- **Equations (verified).**
  - L0(Q(w) | u, C) ∝ Σ_{w ∈ Q(w) ∩ ⟦u⟧ ∩ C} P(w)
  - S1(u | Q, w, C) ∝ exp(α · Util)
  - Util = log L0 − Cost if u is true at w, and −∞ otherwise (an "honesty correction")
  - L1(w, C | u, Q) ∝ S1 · P(Q|w,C) · P(w|C) · P(C)
  - P(C) is uniform over all contexts in the simplest case.
  - **α = 100**: "a relatively high rationality parameter was important for generating the desired inferences." — [Warstadt 2022](https://easychair.org/publications/preprint/WZwz8)
- **Phenomena (verified).**
  - Abusch's genus–species presuppositions: "Tom doesn't have a green card" leads to the inference that Tom is not a US citizen when the QUD is visa need. Over 50% of the posterior mass goes to the context that entails non-citizenship.
  - QUD sensitivity: there is no accommodation when the utterance is an exhaustive answer in all contexts.
  - Gradience: family–genus–species examples with "Olympic sprinter". The paper describes the inference as "a kind of relevance implicature" computed "about alternative common grounds that the speaker could have been assuming". — [Warstadt 2022](https://easychair.org/publications/preprint/WZwz8)
- **Stated limitations (verified).**
  - The account "gives the listener great freedom to accommodate anything that might increase the utility of the speaker's utterance". The world prior has to rein this in.
  - Qing et al.'s change-of-state analysis makes "questionable predictions": it predicts symmetric inferences under QUDpast and QUDnow.
  - "It will also be important to test quantitative predictions of the RSA analysis against human judgments". In other words, the paper has no data fit. — [Warstadt 2022](https://easychair.org/publications/preprint/WZwz8)

**Scontras & Tonhauser (2025): projection of *know* without lexical presupposition**
- **Citation.** Scontras, G., & Tonhauser, J. (2025). Projection without lexically-specified presupposition: A model for *know*. *Proceedings of Sinn und Bedeutung 29*, pp. 1431–1448. — [SuB 29](https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/view/1286)
- **Model (verified).**
  - W = {⟨BEL, C⟩} has four states.
  - There are six utterances: *know*, *not know*, *think*, *not think*, *C* and *not C*. Negations are complements, and only positive *know* entails C.
  - QUDs are partitions, BEL? vs C?, "following Kao et al. (2014)".
  - The literal listener interprets relative to the speaker's private assumptions A ⊆ W.
  - S1 ∝ exp(α(log L0 − C(u))).
  - **L1(w, A | u, Q) ∝ S1(u | w, A, Q) · P(w) · P(A)**. Q is observed.
  - Complex utterances cost twice as much. α = 10 and the A-prior are taken from Qing et al. — [Scontras & Tonhauser 2025](https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/download/1286/1239/2114)
- **Data (verified).**
  - Exp. 1: N = 873 analysed, single-trial between-subjects. It crossed six utterances × QUD × prior (lower/higher) over two items, with a 0–1 likelihood slider for C.
  - Effects: *know* > *think* (β = .35); prior (β = .16); no QUD effect (β = .009, p = .75).
  - Exp. 2: N = 327 analysed, with a much more salient QUD manipulation. The QUD effect then appeared (β = .14). — [Scontras & Tonhauser 2025](https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/download/1286/1239/2114)
- **Fit (verified).**
  - Qualitatively, all three targets are matched: know > think, prior, and QUD.
  - Quantitatively, the predicted P(C) for negated *think* is too high (no neg-raising), and the effects of prior and QUD are stronger in the model than in the data.
  - For simple utterances the literal semantics predicts certainty, but humans are less sure.
  - To repair this, the authors added a **"wonky-world"-style back-off**: L1 resamples in proportion to e^{−KL(posterior‖prior)} over C. They also hand-set a restricted, non-uniform prior over nine "observation-based" A sets (knowledge of C four times as likely as knowledge of BEL, etc.) and changed α to 4.
  - The paper reports no formal parameter estimation or fit statistic. — [Scontras & Tonhauser 2025](https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/download/1286/1239/2114)
- **Alternatives and QUD robustness (verified).** Adding Qing's exhaustive-description alternatives or a maximal QUD "does not improve the model predictions". These variants are in the repo. — [Scontras & Tonhauser 2025](https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/download/1286/1239/2114)
- **Code (verified).** [github.com/judith-tonhauser/SuB29-Scontras-Tonhauser](https://github.com/judith-tonhauser/SuB29-Scontras-Tonhauser) holds the experiments, data, R code and models. A video walkthrough is at [youtu.be/8xjCuqEvVTA](https://youtu.be/8xjCuqEvVTA). — [Scontras & Tonhauser 2025](https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/download/1286/1239/2114)

**Pan & Degen (2023) and Pan (2023): inferring the speaker's and the attitude holder's beliefs**
- **Citation.** Pan, D., & Degen, J. (2023). Towards a computational account of projection inferences in polar interrogatives with clause-embedding predicates. *Proceedings of CogSci 45*, pp. 1079–1085. — [eScholarship](https://escholarship.org/uc/item/13h8r0pv)
- **Model (verified).**
  - The meaning space is belief tuples ⟨b_SP, b_AH⟩ ∈ {p, ¬p, ?} × {p, ¬p, ?, ∅}, giving 12 states.
  - There are five interrogative alternatives: *know p*, *know not p*, *think p*, *think not p*, and the plain polar question.
  - The listener infers the speaker's and attitude holder's beliefs: P_L1(⟨b_SP, b_AH⟩ | u) ∝ P_S1(u | ⟨b_SP, b_AH⟩) · P(b_SP) · P(b_AH). — [Pan & Degen 2023](https://escholarship.org/uc/item/13h8r0pv)
- **Method (verified).**
  - The authors did not derive S1 from a literal semantics. They **reverse-engineered** it with Bayesian data analysis.
  - That meant estimating 60 free production probabilities (12 states × 5 utterances) under uniform [0,1] priors via MCMC. Discretized slider ratings served as proxies for L1, and prior norms from Degen & Tonhauser 2021 served as the prior.
  - The authors justify this by saying that the alternatives and generative semantics are "vastly underdetermined". — [Pan & Degen 2023](https://escholarship.org/uc/item/13h8r0pv)
- **Result (verified).** The model "mirror[s] some, but not all, of the qualitative empirical patterns". The empirical prior effect "is systematically smaller than predicted by the model across all conditions". The authors' explanation is that listeners may mix the empirical prior with a uniform one (citing Degen, Tessler & Goodman 2015). Code: github.com/pennydy/Projectivity RSA, as printed in the paper; the exact repo name may include an underscore. — [Pan & Degen 2023](https://escholarship.org/uc/item/13h8r0pv)
- **Thesis (search summary).** Pan's 2023 Stanford MA thesis compares three RSA models of speaker and attitude-holder belief under *think* and *know*. The predictions "match some but not all" qualitative patterns. — [Pan 2023 thesis](https://purl.stanford.edu/sx158jh3545)

**Empirical targets and the state of the field**
- **Degen & Tonhauser 2025.** Degen, J., & Tonhauser, J. (2025). Projection inferences: On the relation between prior beliefs, at-issueness, and lexical meaning. *Glossa Psycholinguistics* 4(1): 19.
  - Findings: (I) the prior-belief effect on projection persists across predicates; (II) the at-issueness effect varies by predicate; (IIIa) prior beliefs and at-issueness do not interact; (IIIb) priors do not affect at-issueness.
  - "there is no projection analysis on the market that is able to capture these results." — [Degen & Tonhauser 2025](https://doi.org/10.5070/G6011.20798)
- **Their verdict on the RSA analyses (verified).** The RSA analyses of Qing et al. 2016, Warstadt 2022 and Scontras & Tonhauser 2025 "are able to predict projection without assuming that the projective content is lexically specified as presupposed". They show that prior and QUD effects "can be captured". But none captures the "by-predicate projection variation" or the by-predicate QUD effects. Their RSA list also includes Stevens et al. 2017 and Pan & Degen 2023. — [Degen & Tonhauser 2025](https://doi.org/10.5070/G6011.20798)
- **Independence assumption (verified).** RSA projection models assume that priors and at-issueness are independent modulators. Degen & Tonhauser's data support this for 17 of 20 predicates. The exceptions are *see*, *say* and *pretend*. — [Degen & Tonhauser 2025](https://doi.org/10.5070/G6011.20798)
- **Stevens et al. (2017).** Stevens, J., de Marneffe, M.-C., Speer, S., & Tonhauser, J. (2017). Rational use of prosody predicts projection in manner adverb utterances. *CogSci 2017*. This is an RSA projection model with prosodic focus. I verified the citation only. — [Degen & Tonhauser 2025 reference list](https://doi.org/10.5070/G6011.20798)
- **Grove & White (search summary).** Grove, J., & White, A. S. Factivity, presupposition projection, and the role of discrete knowledge in gradient inference judgments. *Natural Language Semantics* (lingbuzz/007450, v1 July 2023, latest December 2025).
  - They compared statistical models in which factive projection is *discrete* (a mixture) with models in which it is *gradient*, using Degen & Tonhauser 2021 data and three new datasets.
  - The discrete models fit better throughout. — [lingbuzz 007450](https://lingbuzz.net/lingbuzz/007450)
- **Social identity and projection.** Mahler (2020, 2022) investigates "the social component" and "social identity information in projection inferences". I only have this as cited in Scontras & Tonhauser. — [Scontras & Tonhauser 2025 references](https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/download/1286/1239/2114)
- **Lassiter (2012), a probabilistic predecessor.** Lassiter, D. (2012). Presuppositions, provisos, and probability. *Semantics & Pragmatics* 5(2), 1–37. It models information states as probability distributions with dynamic update, to derive the proviso problem without ad-hoc conditional strengthening (search summary). Mandelkern & Rothschild (2019, *J. Semantics*) argue that such solutions rely on an implausible independence assumption about accommodation (search summary). — [S&P 5(2)](https://semprag.org/index.php/sp/article/view/sp.5.2)

**Latent-context ("lifted") and QUD-inference relatives**
- **Kao et al. 2014.** QUD-as-partition and joint QUD inference originate with Kao et al. (PNAS 111, 12002–7, nonliteral number words), and Scontras & Tonhauser and Qing et al. adopt the partition treatment. problang.org has a chapter on the QUD-inference model ("Inferring the Question-Under-Discussion"). — [Scontras & Tonhauser 2025](https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/download/1286/1239/2114); [problang ch. 3](https://www.problang.org/chapters/03-nonliteral.html)
- **Degen, Tessler & Goodman 2015 ("wonky worlds").** CogSci 37, pp. 548–553. This model "provides listeners with the means of disregarding an unlikely interpretation, choosing to back off to their prior beliefs instead". It is the template for Scontras & Tonhauser's back-off, and Qing et al. cite it as the precedent for listeners reasoning about which facts the speaker took to be in the CG. — [Scontras & Tonhauser 2025](https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/download/1286/1239/2114); [Qing et al. 2016](https://cocolab.stanford.edu/papers/QingGoodmanLassiter2016-Cogsci.pdf)
- **Goodman & Stuhlmüller 2013.** "Knowledge and implicature" (*TopiCS* 5(1), 173–184). Here the listener reasons about the speaker's access to information. Anderson treats the listener's model of the speaker's knowledge as "Paralleling Goodman and Stuhlmüller (2013)'s information access". — [Anderson 2021](https://aclanthology.org/2021.scil-1.22.pdf)
- **Bergen, Levy & Goodman 2016.** "Pragmatic reasoning through semantic inference" (*S&P* 9(20)) is the lexical-uncertainty / lifted-variable source. Anderson cites it as the motivation for null utterances. — [Anderson 2021](https://aclanthology.org/2021.scil-1.22.pdf)
- **Partner-specific CG.**
  - Hawkins, Franke, Frank, Goldberg, Smith, Griffiths & Goodman, "From partners to populations: A hierarchical Bayesian account of coordination and convention" (*Psychological Review* 130(4), 977–1016). Partner-specific CG emerges from social inference within a dyad, and conventions are population-level priors (search summary). — [arXiv 2104.05857](https://arxiv.org/abs/2104.05857)
  - Bohn, Tessler, Frank and colleagues integrate CG (what is being talked about) with informativeness and semantic knowledge by Bayesian cue integration in children's word learning (search summary). — [Leuphana record](https://fis.leuphana.de/en/publications/predicting-pragmatic-cue-integration-in-adults-and-childrens-infe/)
- **Other CG-adjacent RSA work.** Cohn-Gordon & Bergen ("Verbal irony, pretense, and the common ground", Stanford ms. 2019) and Cohn-Gordon & Qing (SuB 2018, non-literal social meaning) are cited by Anderson as CG-related RSA work. I verified only the citations. — [Anderson 2021](https://aclanthology.org/2021.scil-1.22.pdf)
- **2025 RSA work on negation.** A SCiL 2025 paper on negation polarity asymmetries says that existing RSA extensions, "soft semantics and common ground update", can be applied to these asymmetries (search summary). — [SCiL 2025](https://aclanthology.org/2025.scil-1.7.pdf)

### Inferences
- **The live line of work is S&T-style, and it is empirically fragile.** Every model that has been confronted with data (Scontras & Tonhauser, Pan & Degen) over-predicted prior and QUD effects, and needed either a wonky or KL back-off or freely estimated production probabilities. A consensus-marker RSA should expect the same: a clean RSA will probably over-predict context-by-marker interactions.
- **Warstadt's utility rationalization is the closest mechanism for *ja* in contested contexts.** The listener asks: "under which speaker-CG would *ja p* have high utility?" Combined with a speaker-goal term (Q4), the competing explanations become "the speaker thinks p is shared" versus "the speaker wants me to treat p as shared". This is exactly where an inferred goal strength could come from.
- **Grove & White favour discrete latent states, which matches a mixture formulation.** Their discrete-mixture result suggests a mixture over a few discrete speaker states, such as {sincere consensus belief, strategic presentation, uncertain}. That is likely more identifiable than a continuous g grid.
- **Pan & Degen's free production table makes RSA a plain Bayesian inversion.** Their reverse-engineering approach is structurally what the current noisy-threshold model already does: a free production model, Bayes-inverted. This is a warning sign. If the production side is fit freely per marker, the comprehension predictions reduce to per-marker offsets, which is exactly the leave-one-topic-out (LOTO) result the authors already observed.

### Gaps
- I found no 2026 RSA paper on projection or the CG. The latest items I located are Degen & Tonhauser 2025, Scontras & Tonhauser 2025 and Grove & White's December 2025 version. Recent CogSci 2025–2026 proceedings were not searched exhaustively.
- I did not read Stevens et al. 2017 or the full Grove & White paper.
- I searched for a "probabilistic dynamic semantics" framework by Grove & White and found nothing under that label.

---

## Q4. RSA or Bayesian models of discourse particles, modal particles, evidentials, "of course"-type markers, not-at-issue CG-marking, and models that infer speaker goals or predict belief adoption

### Takeaway
I found **no RSA or Bayesian-pragmatic model of German *ja*, *doch* or *bekanntlich*, of "of course / obviously / as we know", or of hedges like "as far as I know"**. Formal work on modal particles is dynamic or update-semantic, not probabilistic. The closest probabilistic analogs for *goals* and *adoption* come from other domains:
- **Yoon et al.'s politeness model.** The listener jointly infers the state and the speaker's goal weight φ, which is the closest template for "inferred goal strength".
- **Barnett, Griffiths & Hawkins 2022.** A persuasive-goal speaker; listener belief updates depend on expected speaker goals, which is the closest template for "adoption".
- **Sumers et al. 2021.** Action-oriented speaker utility.
- **Burnett's and Henderson & McCready's social-meaning games.** The listener infers the speaker's persona from a variant.

### Cited Findings
- **No RSA model of *ja* / *doch*.** An extended search found nothing that applies RSA to these particles. The formal literature treats *ja* as a speech-act modifier that updates the CG directly, e.g. a Benjamins chapter, "Three German discourse particles as speech act modifiers" (search summary). — [Benjamins la.276.09sch](https://benjamins.com/catalog/la.276.09sch)
- **Recent corpus and experimental work on modal particles.** A 2025 *Dialogue & Discourse* paper, "German modal particles as discourse signals" (16(1), 1–30), finds that *ja* acts as a discourse signal. It describes *doch* as signalling information the hearer should already have, and as marking its prejacent not-at-issue (search summary; the authors' names were not verified). — [D&D 16(1) 2025](https://journals.uic.edu/ojs/index.php/dad/article/download/13570/11961/90035)
- **Commitment vs common belief.** A 2025 *Linguistics & Philosophy* paper argues that the CG should not do double duty, and separates common beliefs from commitments: "we are often committed to things we don't believe" (search summary). — [L&P 2025](https://link.springer.com/article/10.1007/s10988-025-09434-y)
- **Evidentials.** The only probabilistic hit was an eScholarship paper on a "hybrid account" of why evidentials signal speaker uncertainty. It combines reasoning about evidence directness with reasoning about alternatives, and tests it in experiments that vary directness (search summary only; the page did not render, and the title and authors were not verified). — [eScholarship 2ck558fz](https://escholarship.org/uc/item/2ck558fz)
- **Speaker goal weights as a latent variable (verified on problang).**
  - In the politeness model, speaker utility is a φ-weighted mixture of an epistemic utility, log P_L0(s|u), and a social utility, E[V(s)].
  - The listener is a "joint-inference model": P_L1(s, φ | u) ∝ P(s) P(φ) P_S1(u | s, φ), with φ uniform on [0.05, 0.95].
  - The indirect-speech variant adds a *presentational* utility, log P_L1(φ | u), so the speaker cares how the listener will infer their goals. — [problang ch. 9](https://www.problang.org/chapters/09-politeness.html)
- **Yoon et al. 2020.** Yoon, E. J., Tessler, M. H., Goodman, N. D., & Frank, M. C. (2020). Polite speech emerges from competing social goals. *Open Mind*, DOI 10.1162/opmi_a_00035. The model predicts utterance choices "with high quantitative accuracy" and outperforms reduced-goal variants (search summary). — [PMC7672308](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7672308/)
- **Barnett, Griffiths & Hawkins 2022.** "A pragmatic account of the weak evidence effect". *Open Mind* 6, 169–182, DOI 10.1162/opmi_a_00061.
  - The paper extends recursive social reasoning models to persuasive goals.
  - "weak evidence should only backfire when speakers are expected to act under persuasive goals and prefer the strongest evidence".
  - A pragmatic listener model fits the "Stick Contest" data better than alternatives, and code is on GitHub (search summary). — [PMC9692057](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9692057/); [arXiv 2112.03799](https://arxiv.org/abs/2112.03799)
- **Sumers, Hawkins, Ho & Griffiths 2021 (CogSci 43).** "Extending rational models of communication from beliefs to actions". The paper compares belief-oriented, action-oriented and combined speakers in "signaling bandits". Grounding production in future listener actions "results in relevance effects" (abstract). — [arXiv 2105.11950](https://arxiv.org/abs/2105.11950)
- **Social meaning games.** Burnett (2019), "Signalling games, sociolinguistic variation and the construction of style" (*Linguistics & Philosophy* 42, 419–450), combines Third-Wave social meaning, Lewis signalling games and Bayesian speaker/listener reasoning to model the inference of personae (search summary of reference lists and talk abstracts). Henderson & McCready's book *Signaling without Saying* (OUP) applies this approach to dogwhistles as social meaning. — [Burnett publications page](https://sites.google.com/site/heathersusanburnett/heather-burnetts-website/publications); [OUP book](https://academic.oup.com/book/57329)

### Inferences
- **The goal-strength DV has a direct RSA counterpart: Yoon-style φ inference.** Recast "speaker goal strength g" as the weight on a persuasive or action utility versus an informative utility in S1. For example, U = (1−g)·log P_L0(w | u, C) + g·E_L0[P(adopt)] − cost(u). L1 then jointly infers (w, C_S, g). Unlike the current threshold model, this ties g to the *utility* of each marker given the listener's assumed CG, so a marker × pragmatic-controversy interaction in E[g | u] is derived rather than free.
- **The adoption DV needs a Barnett-type element.** In a persuasive-speaker model, a consensus claim from a speaker believed to be strategic can be discounted. It could even backfire, the analog of the weak-evidence effect: "ja, obviously p" from someone you think is pushing an agenda. Adoption would then be L1's posterior on p, or on the action, under uncertainty about the speaker's goal. This predicts heterogeneity, with some listeners raising and some lowering adoption. Averaged, that could look like the constant-only result the authors found.
- **Each marker needs its own semantic hook (proposal, not drawn from the literature).**
  - *ja p*: use condition "speaker assumes p ∈ CG (interlocutor-level)". This is closest to a Qing/Warstadt C constraint.
  - *bekanntlich p*: "p is known in the relevant community". This is a constraint on a community-level prior, i.e. Hawkins-style population convention or CG, rather than the dyadic CG.
  - *soviel ich weiß p*: "speaker has limited or indirect evidence for p". This restricts the speaker's epistemic access (Goodman & Stuhlmüller) or confidence, not the CG, and it lowers the speaker's commitment. The commitment vs common-belief split from the 2025 L&P paper helps to tell it apart from *ja*.
- **Alternatives set (proposal).** {bare assertion "p", ja p, bekanntlich p, soviel ich weiß p, null/say-nothing}, with costs from word length, as in Qing's 2^(−#content words). The bare assertion is the crucial null alternative. Without it, *ja* cannot be informative by contrast. Without a null utterance, the model cannot express "the speaker would not have said anything if p were already settled", which is the Qing QUDnow mechanism.

### Gaps
- I found no probabilistic model of "of course" / "obviously" / "as is well known" or of appeals to consensus. There may be Bayesian-argumentation work on *argumentum ad populum* (Hahn & Oaksford tradition), but I did not search or verify it.
- I did not verify any RSA model of hedges such as "I think" or "as far as I know". Work on uncertainty expressions (e.g. Herbstritt & Franke; Schuster & Degen 2020, *Cognition*, cited in Anderson 2021) models speaker uncertainty, not CG status. Its details were not checked here.
- I could not verify the title, authors or model details of the evidentials paper (eScholarship 2ck558fz).

---

## Q5. Mapping each model onto consensus markers: the latent CG or controversy variable, the alternatives, and what the model can predict about goals and adoption

### Takeaway
None of the CG-RSA models predicts speaker goals or listener adoption off the shelf. They all output posteriors over the world and over the speaker's assumed CG or beliefs. A feasible consensus-marker RSA would be a hybrid:
- Qing/Warstadt joint inference over the speaker's assumed CG, with a small structured prior over context sets.
- A Yoon/Barnett goal variable in the speaker utility.
- Anderson's separation of CG update from private-belief adoption.
- An explicit bare-assertion and null alternative.

### Cited Findings
- **Qing / Warstadt / S&T output.** The output is L1(w, C | u, Q), a joint posterior over worlds and the speaker's context set or private assumptions. In these models Q is observed. — [Qing et al. 2016](https://cocolab.stanford.edu/papers/QingGoodmanLassiter2016-Cogsci.pdf); [Warstadt 2022](https://easychair.org/publications/preprint/WZwz8); [Scontras & Tonhauser 2025](https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/download/1286/1239/2114)
- **Two possible projection DVs in S&T.** Scontras & Tonhauser note that the projection DV could be read off either the marginal over w (C true) or the marginal over A (the speaker assumes C). Degen & Tonhauser define projection as "inferences that the speaker believes" the content. — [Scontras & Tonhauser 2025](https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/download/1286/1239/2114); [Degen & Tonhauser 2025](https://doi.org/10.5070/G6011.20798)
- **Pan & Degen output.** The output is a posterior over the speaker's and attitude holder's belief states, not over goals. — [Pan & Degen 2023](https://escholarship.org/uc/item/13h8r0pv)
- **Anderson output.** The outputs are CG and private-belief trajectories over turns, which is a belief "adoption" analog with no data. — [Anderson 2021](https://aclanthology.org/2021.scil-1.22.pdf)
- **Yoon et al. output.** The output is a joint posterior over the state and the speaker's goal weight φ. — [problang ch. 9](https://www.problang.org/chapters/09-politeness.html)
- **Barnett et al. output.** Listener belief updates that depend on whether the speaker is expected to be persuasive. — [Barnett et al. 2022](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9692057/)

### Inferences
Mapping table. All entries are my proposals, not claims from the sources.

| Source model | Latent "CG / controversy" analog for ja / bekanntlich / sviw | Alternatives needed | Predicts inferred goal g? | Predicts adoption? | Adaptation effort |
|---|---|---|---|---|---|
| Qing et al. 2016 | C = speaker's assumed context set. For markers: whether C_S entails p (*ja*), or whether p is community-known (*bekanntlich*). pc_prag acts as a prior on C_S or C_L (p contested, i.e. not in the CG). pc_prop acts as the world prior P(p) and P(p ∈ CG). | bare *p*, *ja p*, *bekanntlich p*, *sviw p*, null. Costs ∝ length | No | Only as P(p) in L1's posterior | Medium. Marker meaning must be use-conditional, and C must be built from a few propositions |
| Warstadt 2022 | Same C, plus the "utility rationalization" reading: accommodate p ∈ CG when that raises the utility of the marker | Same, plus an honesty constraint (Util = −∞ if false) | Only if a goal term is added | No | Low to medium. The best mechanism for "why use *ja* in a contested context?" |
| Scontras & Tonhauser 2025 | A = speaker's private assumptions. QUD = at-issueness. High pc_prag ≈ p at-issue (QUD = p?), which should weaken "taken-for-granted" inferences, as their QUD effect shows | Same. Their repo is a ready WebPPL template | No | No (P(C) only) | Low to medium. Fork the repo and add a goal term |
| Pan & Degen 2023 | Speaker belief state b_SP ∈ {p, ¬p, ?}. *sviw* maps to b_SP = ?, a weak belief | Same | No | No | Warning: a free production table reduces to per-marker offsets |
| Anderson 2021 | Separate CG_S and CG_L, plus Bel_L. The marker updates CG_L, while adoption is a skepticism-gated Bel_L update | Includes null | No | Yes in form (learning rate), but untested | Medium. Gives the DV split (CG vs belief), not an inference about goals |
| Yoon et al. 2020 / problang ch. 9 | No CG variable. Goal weight φ ↔ g | Their alternatives are evaluative adjectives; would be replaced by the marker set | **Yes** (joint φ inference) | No | Combine with Qing's C |
| Barnett et al. 2022 | No CG variable. Speaker type (persuasive vs informative) | Evidence strengths | Yes (speaker type) | **Yes** (belief update depends on speaker type) | Combine; gives the mechanism for non-monotone adoption |
| Burnett / Henderson & McCready | Persona of the speaker; *bekanntlich* may index "authoritative / in-group" | Variants | Persona, not goal strength | No | Conceptual |

- **A proposed hybrid.** Worlds w = (p true?), each with a pc_prop-based prior. The speaker state σ = (C_S ∋ p?, evidence level e, goal g). The context sets the listener's own CG_L via pc_prag, plus a QUD (p at-issue?). Then:
  - S1(u | w, σ, QUD) ∝ exp(α[(1−g) · log L0(QUD(w) | u, C_S) + g · U_persuade(u; CG_L-model) − cost(u)]).
  - L1(w, σ | u, context) ∝ S1 · P(w) · P(σ | context).
  - The goal DV is E[g | u, context]. The adoption DV is either P_L1(p | u, context) mapped to an action, or a Barnett-style posterior.
  - The key predictions that per-marker offsets cannot produce are sign or size changes of marker effects across low vs high pragmatic controversy, and across topics as a function of pc_prop. That is where the LOTO comparison should focus.

### Gaps
- No source models a marker whose conventional meaning is *about* the CG (as opposed to deriving CG inferences from truth-conditional content). How to write L0 for a use-conditional or expressive meaning inside RSA is therefore unanswered by the literature I found. One option is to treat it as a felicity filter on (u, C_S).

---

## Q6. Known limitations, identifiability issues and empirical failures of CG-RSA models

### Takeaway
The CG-RSA family has a thin empirical record:
- Qing et al. 2016, Warstadt 2022 and Anderson 2021 fit no data.
- Scontras & Tonhauser 2025 needed hand-set priors over assumptions and a KL back-off, and still over-predicted prior and QUD effects.
- Pan & Degen 2023 estimated 60 free production probabilities and still over-predicted prior effects.
- Degen & Tonhauser 2025 find no model captures by-predicate variation.

More generally, RSA's added value over literal or baseline models has failed to appear in some reference-game and exhaustivity tests. All of this parallels the authors' leave-one-topic-out (LOTO) finding.

### Cited Findings
- **Qing et al. 2016.**
  - No empirical test. — [Scontras & Tonhauser 2025](https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/download/1286/1239/2114)
  - The predictions depend on a hand-built CG prior (observation probability .4 plus 5% noise) and on an assumed non-maximal QUD. A uniform prior over context sets fails to produce projection. — [Qing et al. 2016](https://cocolab.stanford.edu/papers/QingGoodmanLassiter2016-Cogsci.pdf)
  - Warstadt calls its change-of-state predictions "questionable", because they are symmetric across QUDpast and QUDnow. — [Warstadt 2022](https://easychair.org/publications/preprint/WZwz8)
- **Warstadt 2022.**
  - Requires α = 100.
  - The listener has "great freedom to accommodate anything".
  - No data. — [Warstadt 2022](https://easychair.org/publications/preprint/WZwz8)
- **Scontras & Tonhauser 2025.**
  - Quantitative mismatches: negated *think* is too high, and the prior and QUD effects are too strong.
  - Literal semantics makes simple assertions too certain.
  - The fixes are ad hoc: a KL-divergence back-off, a hand-weighted prior over nine A sets, and α changed from 10 to 4.
  - In Exp. 1 the QUD manipulation failed (p = .75) until it was made very salient. — [Scontras & Tonhauser 2025](https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/download/1286/1239/2114)
- **Pan & Degen 2023.** The alternatives and generative semantics are "vastly underdetermined", so S1 was reverse-engineered as 60 free parameters. The empirical prior effect is "systematically smaller than predicted ... across all conditions". — [Pan & Degen 2023](https://escholarship.org/uc/item/13h8r0pv)
- **Degen & Tonhauser 2025.** "no analysis on the market" captures by-predicate projection variation together with prior and at-issueness effects. The RSA independence assumption holds for 17 of 20 predicates but not for *see*, *say* or *pretend*. — [Degen & Tonhauser 2025](https://doi.org/10.5070/G6011.20798)
- **Grove & White.** Discrete (mixture) models of factive projection fit better than gradient models on four datasets (search summary). — [lingbuzz 007450](https://lingbuzz.net/lingbuzz/007450)
- **Anderson 2021.**
  - Simulations only.
  - Weighted sampling makes the CG flip-flop.
  - Naive difference-based sampling makes non-committal speakers select contradictions.
  - The single-world speaker objective is "too narrow" for multi-turn talk. — [Anderson 2021](https://aclanthology.org/2021.scil-1.22.pdf)
- **General RSA, Sikos et al. 2021.** Sikos, Venhuizen, Drenhaus & Crocker (2021), *PLOS ONE* 16(3): e0248388. RSA "provides a strong fit to listener responses, but it does not perform better than the baseline literal listener model". Listeners "only rarely" use speaker informativity (search summary). — [PMC7968720](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7968720/)
- **General RSA, Cremers, Wilcox & Spector.** "Exhaustivity and anti-exhaustivity in the RSA framework: Testing the effect of prior beliefs" (arXiv 2022).
  - Baseline RSA predicts anti-exhaustive readings under some priors, but the data show "no anti-exhaustivity effects".
  - Speakers' choices are prior-sensitive.
  - The best models include an encapsulated, semantic exhaustivity mechanism.
  - I did not verify the journal publication; it is possibly *Cognitive Science* 2023. — [arXiv 2202.07023](https://arxiv.org/abs/2202.07023)

### Inferences
- **Identifiability in the authors' own setting.** The design has 3 markers (+ bare) × 2 pragmatic-controversy levels × 8 topics, with two slider DVs. A Qing-style model would have to estimate α, costs, the C-prior structure, possibly a QUD prior, and goal-prior parameters. These trade off with one another: higher α vs a sharper C prior, or cost vs goal prior. As S&T and Pan & Degen show, the field's response to misfit has been to add flexible components, a back-off or a free production table. That erodes exactly the cross-condition constraints that would let RSA beat per-marker offsets.
- **Prefer strong constraints over flexibility.** To make an RSA rebuild worth it, (i) fit S1's few global parameters on the *production* experiment and (ii) predict comprehension zero-shot or with at most one link parameter. The test is then whether the *marker × pc_prag* and *marker × pc_prop* interactions in E[g] beat offsets in LOTO. If they do not, the Sikos-style outcome (no gain over a literal or offset baseline) is the honest conclusion.
- **Adoption needs a separate mechanism.** All the CG-RSA models predict *inferences* (about w, C or speaker beliefs), not *acceptance*. Anderson's skepticism learning rate and Barnett's persuasive-speaker discounting are the only adoption-relevant mechanisms I found. Both suggest that adoption may be dominated by individual differences in trust or skepticism, which a group-level model reduces to a constant. A random-effects skepticism parameter, or a mixture of credulous and vigilant listeners in Grove & White style, is the natural place to look.
- **Prefer discrete speaker types to a continuous grid.** Grove & White's discrete-better-than-gradient result, and the failure of continuous gradience accounts to capture by-predicate variation, both point toward discrete speaker types, e.g. {sincere-consensus, strategic-persuader, uncertain}. These are likely more identifiable than a continuous (pc_prop, pc_prag, g) grid.

### Gaps
- I found no published case where a CG-RSA model was compared by out-of-sample cross-validation against an offset or regression baseline. Formal model comparison appears only in Grove & White (statistical, non-RSA models) and in Cremers et al.
- I could not check whether Scontras & Tonhauser have a later journal version with a formal parameter fit (after SuB 29, 2025).
