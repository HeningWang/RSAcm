# Formal models of backgrounded persuasion, deniability and epistemic vigilance: what a CG-RSA model of *ja* vs *bekanntlich* must add

Scope: formal (game-theoretic, Bayesian, RSA) models relevant to the planned Wang & Franke model. In that model the CG is a probability distribution (Anderson 2021), and consensus markers are CG updates with the same truth-conditional content p:
- **ja p** adds a backgrounded, not-at-issue (NAI) claim that p is already shared;
- **bekanntlich p** adds an explicit, at-issue (AI) claim that p is community knowledge.

The model should contain two positions as parameter regimes:
- **"backdoor"**: NAI content enters CG and belief without scrutiny;
- **"vigilance"**: all content is scrutinised through reasoning about the speaker.

This file builds on `research_notes/共识标记 RSA 重建可行性/common_ground_rsa_models.md` (Anderson 2021, Warstadt 2022, Scontras & Tonhauser 2025, Qing et al. 2016) and `argumentative_social_goal_rsa.md` (Barnett et al. 2022, Fang et al. 2025/2026, Yoon et al., Pulapura et al. 2026, Young & de-Wit 2025, Cheng et al. 2026). It does not repeat those notes. Where a model was covered there, it is only cross-referenced or its equation is restated for the synthesis. It also builds on `modeling/cg_rsa_prototype/README.md` (v1: KL back-off applied only to scrutinised content; Candidate 1: markers as CG updates).

**Verification legend.**
- **[read]**: I read the relevant passage of the primary text this session (PDF text extracted locally); equations are transcribed from it.
- **[abstract]**: only the abstract, a repository record or a search summary was available.
- **[prior-notes]**: verified in the earlier note files cited above.
- **[DOI-only]**: citation known, content from background knowledge, not re-read this session.
- Everything under "Inferences" is my synthesis, not a claim of any cited source.

---

## Q1. Game-theoretic and signaling models of indirect speech, insinuation and deniability

### Takeaway
The deniability literature supplies three formal ideas the new model needs:
1. **Pinker, Nowak & Lee (2008).** Indirectness is optimal only when the hostile and the cooperative hearer have *different, non-linear reaction thresholds* to the same signal.
2. **Asher & Lascarides (2013).** Separates **safety** (is content undeniably on the public record?) from **credibility** (should the public commitment be believed?). This maps directly onto CG update vs. private belief.
3. **Pinker et al.'s "common knowledge" corollary and Camp (2018).** Direct speech creates common knowledge and puts content on the record, while indirect content may stay off it.

None of these models treats *presupposed or NAI* content as a distinct encoding with its own deniability or challenge cost. All work with implicature or vagueness (degree of directness). None is an RSA model fitted to graded comprehension data.

### Cited Findings
- **Pinker, Nowak & Lee (2008), "The logic of indirect speech", *PNAS* 105(3): 833–838 [read].**
  - Variables of the "Rational Briber" model:
    - q, the proportion of honest officers;
    - c0, the bribe;
    - c1, the ticket, with c1 > c0;
    - c2, the arrest for bribery, with c2 > c1;
    - d, the "directness", which "corresponds to the degree of vagueness of the proposition (the number of readings) and the proportion of those readings that are consistent with its being a bribe";
    - L, a decision function mapping d to the probability p that an officer treats the utterance as a bribe.
  - Expected cost:
    - y_c = c0·p + c1(1−p) facing a corrupt cop;
    - y_h = c2·p + c1(1−p) facing an honest cop;
    - y = q·y_h + (1−q)·y_c.
  - With a shared linear L, indirectness is never optimal. If q > (c1−c0)/(c2−c0), the driver should not bribe (d = 0); otherwise the most direct bribe is optimal (d = 1).
  - With distinct decision functions: **y = q{c2·L_h(d) + c1[1−L_h(d)]} + (1−q){c0·L_c(d) + c1[1−L_c(d)]}**. With step functions:
    - y = c1 if d < d_c;
    - y = q·c1 + (1−q)·c0 if d_c < d < d_h;
    - y = q·c2 + (1−q)·c0 if d_h < d.
  - The intermediate region is optimal, a "formal implementation of the everyday concept of plausible deniability". The result extends to sigmoid L_h, L_c "as long as corrupt officers have lower threshold parameters than honest officers".
  - The rationale for d_h > d_c is the honest cop's "burden of proof in a prosecution".

  — [PNAS PDF (Harvard)](https://scholar.harvard.edu/sites/scholar.harvard.edu/files/pinker/files/pnas_logic_of_indirect_speech.pdf); [DOI](https://doi.org/10.1073/pnas.0707192105)
- **Pinker et al. (2008), "language as a digital medium" [read].**
  - "indirect speech merely provides shared individual knowledge, whereas direct speech provides common knowledge, and relationships are maintained or nullified by common knowledge of the relationship type."
  - After a blatant proposition, "it's out there" and "he can't take it back". Maintaining a relationship against contrary common knowledge "would entail the listener relinquishing her claim to rationality, resolve, or honesty."

  — [PNAS PDF](https://scholar.harvard.edu/sites/scholar.harvard.edu/files/pinker/files/pnas_logic_of_indirect_speech.pdf)
- **Lee & Pinker (2010), "Rationales for indirect speech: The theory of the strategic speaker", *Psychological Review* 117(3): 785–807 [abstract].**
  - Indirectness is the choice of a speaker "uncertain of whether the hearer is cooperative or antagonistic".
  - It also offers "higher-order plausible deniability by preempting certainty, gossip, and common knowledge" even when the hearer's willingness is known. This is tested with vignette judgments, not model fits.

  — [UMN record](https://experts.umn.edu/en/publications/rationales-for-indirect-speech-the-theory-of-the-strategic-speake/); [Pinker page](https://stevenpinker.com/publications/rationales-indirect-speech-theory-strategic-speaker)
- **Mialon & Mialon (2013), "Go figure: The strategy of nonliteral speech", *AEJ: Microeconomics* 5(2): 186–212 [abstract].**
  - An equilibrium model in which words carry non-literal meanings.
  - Figurative speech is more likely when the listener gains more from understanding correctly.
  - Applications: terseness, irony, veiled bribery. The model justifies strict punishment of *attempted* bribery.

  — [DOI](https://doi.org/10.1257/mic.5.2.186); [abstract repost](https://academicnewsletter.sufe.edu.cn/info/334332)
- **Asher & Lascarides (2013), "Strategic conversation", *Semantics & Pragmatics* 6(2): 1–62 [read].**
  - "an implicature is safe when it can be reliably treated as a matter of public record."
  - In the Bronston perjury case, the indirect negative answer is "highly salient" but "not safe … for it was deniable". "Safety carves out that part of discourse content that is undeniably part of the public record."
  - A version that triggers presupposition binding (*only*) yields an implication that "could be wrong, but not plausibly deniable". Content resting on presupposition binding is therefore *safer* (more on-record) than coherence-based implicature.
  - **Safety vs. credibility**: "credibility evaluates whether the speaker's public commitments can be believed. Safety, on the other hand, evaluates inferences that identify what the speaker's public commitments are. The identification of what is and what must be a matter of public record is logically prior to that of determining the credibility of those commitments."

  — [S&P PDF](https://semprag.org/index.php/sp/article/download/sp.6.2/pdf/6016); [S&P page](https://semprag.org/article/view/2820)
- **Asher & Lascarides (2013), Definition 3 "Safe Public Commitment" [read].** "A receiver R's interpretation m of a signal s is a safe representation of a speaker S's public commitment in a game G if and only if in any permissible extension G′ of G that includes at least one signal s′ that monotonically entails m, α*(s) = m remains an optimal strategy for R in the extended game G′". In other words, an interpretation is safe if it survives adding the *explicit* alternative that the speaker could have used. In the symbolic version (their eq. 14), safety holds iff T + (S′×M′) |∼ G(S′×M′) ∧ CP-solution_R(φ, G(S′×M′)). — [S&P PDF](https://semprag.org/index.php/sp/article/download/sp.6.2/pdf/6016)
- **Camp (2018), "Insinuation, common ground, and the conversational record", in *New Work on Speech Acts* (OUP), 40–66 [abstract].**
  - Insinuation is speaker meaning that communicates "potentially risky attitudes and contents without adding them to the conversational record, or sometimes even to the common ground".
  - The deniability test is whether the speaker could coherently deny the meaning if a hearer or third party attributed it to them.
  - The account is motivated by parties "whose interests are not fully aligned, or who do not know their degree of alignment".

  — [PhilArchive](https://philarchive.org/rec/CAMICG); [OUP chapter](https://academic.oup.com/book/9256/chapter/155949220)
- **Henderson & McCready (2024), *Signaling without Saying* (OUP) [abstract].**
  - Dogwhistles are modeled in "Bayesian signaling games where speakers are attempting to signal their sociolinguistic persona to listeners who are attempting to detect the persona". Concealment from one subaudience is the source of deniability.
  - The account explains how dogwhistles "help establish trust with an audience, even when expressing false propositions". The earlier paper "Dogwhistles, trust and ideology" (Amsterdam Colloquium 2019/2020) belongs to this line.
  - I did not verify the exact deniability formalism.

  — [OUP book](https://academic.oup.com/book/57329); [QMUL seminar abstract](https://qmul.ac.uk/sllf/linguistics/events/past-events/2021---2024/linguistic-seminar-series---signaling-without-saying-the-semantics-and-pragmatics-of-dogwhistles.html)
- **Smaldino, Flamson & McElreath (2018), "The evolution of covert signaling", *Scientific Reports* 8: 4905 [abstract].** An evolutionary model of signals that the intended audience receives while others miss them. Covert signaling helps assortment while avoiding alienating dissimilar partners. — [DOI](https://doi.org/10.1038/s41598-018-22926-1); [bioRxiv](https://www.biorxiv.org/content/10.1101/132407v4)
- **Blume & Board (2014), "Intentional vagueness", *Erkenntnis* [abstract].** Strategic senders choose less precise messages, and intentional vagueness rises as interests diverge. — [working-paper PDF](https://webarchive.ucr.edu/economics.ucr.edu/wp-content/uploads/2019/11/Blume.pdf)
- **Franke and colleagues [prior-notes].** I found no Franke paper specifically on deniability or insinuation. The relevant game-theoretic pieces are:
  - Franke & van Rooij (2015), persuasion, manipulation, propaganda;
  - de Jaegher & van Rooij (2014), conflicting interests;
  - Franke, Dulcinati & Pouscoulous (2020), under-informativity, uninformativity and lies;
  - Franke, Jäger & van Rooij on vagueness in signaling games ([LENLS 2010 PDF](https://staff.fnwi.uva.nl/r.a.m.vanrooij/pre_proc_lenls2010.pdf)).

  — see `argumentative_social_goal_rsa.md` Q1.
- **Achimova, Franke & Butz (2025), "The alignment model of indirect communication", *PLOS One* [prior-notes].** This is an RSA model of indirectness. Its utility mixes an informative goal and a social-alignment goal; there is no deniability term. — [PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12118985/)

### Inferences
- **Pinker's two-threshold structure is the formal template for a "challenge cost" on NAI content.**
  - Replace "officer reacts to bribe" with "listener challenges the content".
  - Encoding (AI vs. NAI) plays the role of directness d. A challenge function L_vigilant(enc) and a challenge function L_credulous(enc) give the probability of challenging.
  - Backgrounding pays for a persuasive speaker exactly when the threshold for challenging NAI content is *higher* than for AI content (Lorson 2022; Q5), as d_h > d_c is for the honest cop.
  - The bribe model also shows when a speaker would *not* background. If q, the share of vigilant hearers, is high and the cost of being caught (c2, a detected manipulation) is high, the optimal encoding moves to "say nothing" or to fully explicit.
- **Asher & Lascarides' safety/credibility split is the cleanest existing formal statement of "CG update ≠ belief update".**
  - "Safety" means the content is on the record: it enters CG_L. "Credibility" decides private belief.
  - A *ja* claim is a conventional NAI commitment, not a coherence-based implicature, so on their analysis it should be **safe**: it is on the record and *not* deniable. Its credibility is a separate question.
  - This argues against modeling *ja* as "deniable insinuation". The backdoor, if it exists, would come from low *scrutiny of credibility* for safe NAI content, not from deniability.
- **Pinker's "digital medium / common knowledge" corollary gives the two markers a dissociation.**
  - *bekanntlich p* explicitly puts "p is common knowledge" on the record. A hearer who does not know p must then either accept a public claim that contradicts their own state or reject it on the record.
  - *ja p* makes the same claim off the main line. Rejecting it requires a meta-linguistic "Moment mal" move.
  - This is a relationship-negotiation cost of challenge (Part 2 of Pinker et al.), which a model can encode as a social cost term.
- **Speaker-side strategic choice.** Pinker/Lee, Camp and Lorson (Q5) all imply a speaker who *chooses* encoding in anticipation of the hearer's scrutiny regime. A vigilant L1 should therefore treat the choice of *ja* over *bekanntlich* or bare as evidence about the speaker's type. Under vigilance this produces *meta-vigilance*: backgrounding is itself suspicious. This is the counterpart of Barnett et al.'s S2 bias-cost term (Q3).

### Gaps
- I could not extract the exact game or utility definitions in Henderson & McCready's book or their Amsterdam Colloquium paper, or Mialon & Mialon's model.
- I found no game-theoretic or RSA model of **presupposition or NAI content as a deniability device** with fitted data. Asher & Lascarides suggest the opposite: presupposition-based content is *less* deniable.
- I found no formal model of "higher-order deniability" (Lee & Pinker 2010) beyond verbal argument.

---

## Q2. Bayesian models of testimony, source reliability, and consensus as evidence (independence and correlation)

### Takeaway
Bayesian epistemology and cognitive science provide closed-form likelihoods for discounting a report by source reliability:
- **Bovens & Hartmann:** a reliable-vs-randomizer source.
- **Olsson:** a continuum of reliability, including liars.
- **Harris et al. 2016, Young & de-Wit 2025:** expertise, trustworthiness and bias nodes.

They also provide a tested model of **learning from aggregated opinion**: Oktar, Lombrozo & Griffiths (2024), with a binomial likelihood and Beta posterior mean (X1+1)/(N+2). Two findings bear on *bekanntlich*'s claim of "community knowledge". People often fail to discount *dependent* or *repeated* consensus (the "illusion of consensus"). Yet dependence is not always uninformative (Pilditch et al. 2020). None of these models distinguishes an explicit consensus report from one presupposed in passing.

### Cited Findings
- **Bovens & Hartmann (2003), *Bayesian Epistemology* (OUP), as formalised in Merdes, von Sydow & Hahn (2021), "Formal models of source reliability", *Synthese* 198: 5773–5801 [read].**
  - A reliable source is perfectly reliable. An unreliable source is a **randomizer** that reports positively with probability a, "unrelated to the true state of the world".
  - P(REP=1|H=1,REL=1) = 1, P(REP=1|H=0,REL=1) = 0, and P(REP=1|H,REL=0) = a.
  - Posteriors (parenthesisation corrected from the PDF text extraction):
    - **P*(H) = P(H)[P(REL) + (1−P(REL))a] / {P(H)[P(REL) + (1−P(REL))a] + (1−P(H))(1−P(REL))a}**
    - **P*(REL) = P(H)P(REL) / [P(H)P(REL) + (1−P(REL))a]**
  - The randomization parameter a "allows sources to be biased toward a particular type of report". Changing it "can have significant effects on the overall behavior of the model". The default is a = 0.5.

  — [Birkbeck OA PDF](https://eprints.bbk.ac.uk/id/eprint/31658/4/31658a.pdf); [DOI](https://doi.org/10.1007/s11229-020-02595-2)
- **Olsson (2011) model, as given by Merdes et al. (2021) [read].**
  - Credence update: **P_{t+1}(H) = M[τ_t]P_t(H) / {M[τ_t]P_t(H) + (1−M[τ_t])(1−P_t(H))}**.
  - Reliability update: **τ_{t+1}(x) = τ_t(x)·[xP_t(H) + (1−x)(1−P_t(H))] / {M[τ_t]P_t(H) + (1−M[τ_t])(1−P_t(H))}**.
  - τ is a Beta reliability distribution with mean M. "the distribution's mean increases with belief-congruent evidence and shrinks with belief incongruent evidence".
  - Normative problems:
    - "the choice of priors determines whether evidence is supporting or refuting evidence";
    - in simulations there are regions "where the Olsson model cannot learn that a source is anti-reliable";
    - BH "could easily be revised to make reliability a ternary variable (reliable, randomizer, liar)".

  — [Birkbeck OA PDF](https://eprints.bbk.ac.uk/id/eprint/31658/4/31658a.pdf)
- **Merdes et al. (2021) on decomposing reliability [read].** Both the testimony literature and Harris et al. (2016) "decomposed 'reliability' into more fine-grained concepts such as veracity, bias, and accuracy". The BH model "is not a plausible generative model of assertion" but is a plausible "minimal model that the focal agent can form about an unknown source". — [Birkbeck OA PDF](https://eprints.bbk.ac.uk/id/eprint/31658/4/31658a.pdf)
- **Harris, Hahn, Madsen & Hsu (2016), "The appeal to expert opinion", *Cognitive Science* 40(6): 1496–1533 [prior-notes; abstract].** A Bayes net with **expertise** and **trustworthiness** nodes. Quantitative convincingness ratings were "broadly consistent" with it. — [Birkbeck](https://eprints.bbk.ac.uk/id/eprint/12931)
- **Young & de-Wit (2025), "The Bias-and-Expertise Model", *Cognitive Science* e70141 [prior-notes].** It adds a **bias** node ("claims aligned with an agenda regardless of truth"). It predicts joint belief revision and revised source perception, validated in a preregistered study. — [DOI](https://doi.org/10.1111/cogs.70141)
- **Hahn & Oaksford (2007), "The rationality of informal argumentation", *Psych. Review* 114: 704–732 [prior-notes; abstract].** Fallacies are argument forms whose strength depends on content. Hahn, Harris & Corner (2009, *Informal Logic*) argue that "argument content and source reliability should interact to determine argument strength". I did not find a dedicated formal Hahn–Oaksford treatment of *ad populum* in this session. — [DOI](https://doi.org/10.1037/0033-295X.114.3.704); [Informal Logic record](https://distantreader.org/stacks/journals/il/il-428.pdf)
- **Oktar, Lombrozo & Griffiths (2024), "Learning from aggregated opinion", *Psychological Science* 35(9): 1010–1024 [read].**
  - θ = P(S). Opinions x_i are treated as independent, with a binomial likelihood P(x_i=1|θ) = θ.
  - With a uniform prior, the posterior mean is **E[θ|X] = (X1+1)/(N_X+2)**. This is "a linear function of the proportion X1/N_X and the uninformed guess 1/2". It "justifies the use of a simple strategy—combining priors and proportions".
  - Competitors:
    - **UPCO**, P(S|x_0..x_n) = ∏x_i / [∏x_i + ∏(1−x_i)], which is sensitive to the absolute margin;
    - **Competence** (Romeijn & Atkinson 2011), P(S|X1,X0) = [(N_X+1)!/(X1!X0!)]∫_0^{.5} r^{X1}(1−r)^{X0}dr. This is printed as in the PDF extraction and should be checked against the original before reuse.
  - Three experiments, N = 886. Judgments were best matched by the Bayesian model, though some participants followed alternatives. The masked game-show paradigm "brackets the role of priors", and Experiment 3 reintroduces priors.

  — [PDF](https://cognition.princeton.edu/sites/g/files/toruqf3386/files/documents/Oktar_Learning_From_Aggregated_Opinion.pdf); [DOI](https://doi.org/10.1177/09567976241251741)
- **Oktar & Lombrozo (2025), "How aggregated opinions shape beliefs", *Nature Reviews Psychology* (review) [read].**
  - Three features govern the informativeness of aggregated opinion: **quantity**, **reliability** and **dependence**.
  - "people typically underweight the influence of dependence". "In some studies, people have failed to distinguish between independent and repeated information at all (unless prompted explicitly)" (citing Yousif, Aboody & Keil 2019 and Desai, Xie & Hayes).
  - Belief change on learning of a scientific consensus depends on perceiving scientists "as competent and trustworthy". A majority formed by deliberation is trusted more than one forced by "an angry member".

  — [PDF](https://cognition.princeton.edu/sites/g/files/toruqf3386/files/documents/OktarLombrozo-NatureReviews-2025.pdf); [DOI](https://doi.org/10.1038/s44159-024-00398-7)
- **Pilditch, Hahn, Fenton & Lagnado (2020), "Dependencies in evidential reports: The case for informational advantages", *Cognition* 204: 104343 [abstract].** The usual view that dependence is redundancy "conflates the structure of a dependency network with the observations made across that network". With structural dependence plus partial or contradicting observations, dependent reports can support a hypothesis *more* than independent ones. Lay reasoners accept the assumptions but "fail to recognize what those structures imply". — [UCL OA PDF](https://discovery.ucl.ac.uk/id/eprint/10108145/1/Dependencies%20in%20evidence%20reports%20-%20Pilditch,%20Hahn,%20Fenton,%20Lagnado.pdf); [Birkbeck](https://eprints.bbk.ac.uk/id/eprint/40763)
- **Yousif, Aboody & Keil (2019), "The illusion of consensus", *Psych. Science* 30: 1195–1204 [DOI-only, as cited in Oktar & Lombrozo 2025].** People fail to distinguish true consensus from false, repeated-source consensus. — [DOI](https://doi.org/10.1177/0956797619856844)
- **Cook & Lewandowsky (2016), *TopiCS* [prior-notes].** Consensus information backfired for strong free-market supporters. This is modeled as distrust of climate scientists in a Bayes net. — [DOI](https://doi.org/10.1111/tops.12186)
- **Shafto, Eaves, Navarro & Perfors (2012), "Epistemic trust" [prior-notes].** Joint inference of informant knowledgeability and helpfulness, including use of consensus among informants. — [DOI](https://doi.org/10.1111/j.1467-7687.2012.01135.x)

### Inferences
- **bekanntlich is testimony *about* consensus.** Its contribution to belief in p is a two-stage reliability problem:
  1. Is the speaker's consensus report reliable? This is BH or Olsson applied to the claim "kg", with randomization or bias parameter a and speaker reliability ρ.
  2. If a consensus exists, how informative is it about p? This is the Oktar binomial/Beta model, with an effective N reduced by dependence.

  A compact form: **P(p | bek) = Σ_kg P(p|kg)·P_BH(kg | REP_kg; ρ, a)**, where P(p|kg=1) comes from the aggregated-opinion model with effective sample size N_eff.
- **ja's dyadic claim (the hearer knows p) is self-verifiable by the hearer.** A hearer who did not know p has *direct* evidence that the claim is false. In BH terms this is a report contradicting a near-certain observation, which drives P*(REL) down. This is a strong vigilance prediction: in the "new" context *ja* should *lower* speaker credibility more than *bekanntlich*. The backdoor regime predicts the opposite, because the NAI claim is not evaluated. The contrast is diagnostic.
- **The "illusion of consensus" result offers an empirical mechanism for a backdoor that is not unique to NAI content.** Listeners under-discount dependent consensus. A model in which *bekanntlich*'s "everyone knows" is taken at face value (N_eff too large) is a *credulous* regime for AI content too. The two regimes therefore need to be crossed with "consensus credulity", not only with at-issue status.
- **The Olsson pathology bears on design.** Whether evidence is "supporting or refuting" depends on the prior. The listener's prior on p is thus a confound that must be manipulated or measured (topic norming) to discriminate backdoor from vigilance.

### Gaps
- I could not read Harris et al. (2016) or Young & de-Wit (2025) in full, so their CPT equations are not transcribed here.
- I found no formal Hahn–Oaksford model of *ad populum* in this session.
- I found no Bayesian testimony model that distinguishes **how** a report is encoded (presupposed vs. asserted). All testimony models take the report as a single proposition.

---

## Q3. RSA and probabilistic-pragmatics models of vigilance, biased speakers, deception and persuasion

### Takeaway
The RSA vigilance machinery is in place:
- Barnett et al. (2022) β-weighted persuasive utility, with joint inference of β and an S2 that pays a cost for appearing biased;
- Fang et al. (2025, 2026), with a joint L1 over goal type ψ;
- Oey et al. (2023), recursive lie design and detection;
- Ransom et al. (2017), deception without lying, with inferred helpfulness;
- Yoon et al., joint goal inference.

The strongest empirical lesson is that **human listeners are only weakly vigilant**. In Fang et al. (2026), sensitivity to under-informativity was low even with warnings, and a "truth-default" prior over speaker types fit better. Every one of these models applies vigilance *uniformly* to the utterance. None routes AI and NAI content differently.

### Cited Findings
- **Barnett, Griffiths & Hawkins (2022), *Open Mind* 6: 169–182 [prior-notes].**
  - U(u;w,w*) = ln P_L0(w|u) + β·ln P_L0(w*|u).
  - Joint L1: P_L1(w,β|u) ∝ P_S1(u|w,β)P(w).
  - S2 with a bias cost: P_S2(u|w,β) ∝ exp(|β|·ln(P_L1(w*|u) − w_c·C(u))), with C(u) = E_{β∼P_L1(·|u)}[|β|].
  - Weak evidence backfires only when the listener expects persuasive speakers to show the strongest evidence.

  — [ar5iv](https://ar5iv.labs.arxiv.org/html/2112.03799); [DOI](https://doi.org/10.1162/opmi_a_00061)
- **Fang, Guan, Wu, Franke & Hawkins (2026), Proc. CogSci 48: 624–629 [prior-notes].**
  - Speaker: P_S1(u|O,ψ) ∝ exp[αV(u;O,ψ)]·𝟙[True(u,O)], with V_inf = log P_L0(O|u) and V_pers± = ±E_L0[θ|u].
  - Vigilant L1: P_L1(θ,ψ|u) ∝ P(θ)P(ψ)P_S1(u|θ,ψ). The credulous L1 fixes ψ = inf.
  - Comprehension (N = 726): low sensitivity to under-informativity even when warned. Listener models differed by log-lik < 1. α for speaker-type inference fell to floor. A truth-default prior [.25,.50,.25] fit better.

  — [escholarship](https://escholarship.org/uc/item/5804m2tm)
- **Fang, Hawkins, Wu & Franke (2025), CogSci 47 abstract [prior-notes].** Vigilant listeners recover true states from persuasive speakers by "reasoning about alternative utterances". Convergence is slower. — [PDF](https://journalpub.escholarship.org/cognitivesciencesociety/article/50060/galley/38022/download)
- **Ransom, Voorspoels, Perfors & Navarro (2017), "A cognitive analysis of deception without lying", Proc. CogSci 39: 992–997 [abstract].**
  - Extends Bayesian models of cooperative (pedagogical) communication "with higher-level inference about whether the sender is helpful".
  - Senders weigh "how suspicious the receiver is likely to be and how much truth must be disclosed in order to mislead".

  — [Adelaide repository](https://digital.library.adelaide.edu.au/items/48a363c2-10dc-4294-a9e0-2abe23a9c554); [handle](https://eres.library.adelaide.edu.au/dspace/handle/2440/111253)
- **Oey, Schachner & Vul (2023), "Designing and detecting lies by reasoning about other agents", *JEP: General* [prior-notes; abstract].** Liars choose lies by simulating detection, and detectors reason about how a liar would have lied. Code: github.com/la-oey/RationalLying. — [DOI](https://doi.org/10.1037/xge0001277)
- **Vignero (2024), "Updating on biased probabilistic testimony", *Erkenntnis* 89(2): 567–590 [prior-notes; abstract].** RSA agents "discount for the biases they perceive their interlocutors to have". — [DOI](https://doi.org/10.1007/s10670-022-00545-7)
- **Sumers, Ho, Griffiths & Hawkins (2024), *Psych. Review* 131(1): 194–230 [prior-notes].** Speaker utility mixes epistemic and decision-theoretic utility. — [DOI](https://doi.org/10.1037/rev0000437)
- **Yoon, Tessler, Goodman & Frank (2016, 2020) [prior-notes].** Joint L1 P(s,β̂|w) ∝ P_S1(w|s,β̂)P(s)P(β̂). Goal-inference sliders fit at r² = 0.82. S2 adds a self-presentation goal ω_pres·log P_L1(φ|u). — [escholarship](https://escholarship.org/uc/item/6dm139m8); [Open Mind DOI](https://doi.org/10.1162/opmi_a_00035)
- **Cummins & Franke (2021); Carcassi, Wang, Cummins & Franke (2026) [prior-notes].**
  - Argumentative utility: β·log P_L0(s|⟦u⟧) + (1−β)·argstr(u,H0,H1) − cost(u).
  - Maximin and model-free argstr beat the log-likelihood-ratio form.
  - Cummins & Franke's listener rules (naive, strict, bounded) are informal.

  — [Frontiers](https://www.frontiersin.org/journals/communication/articles/10.3389/fcomm.2021.662027/full); [escholarship](https://escholarship.org/uc/item/2bq1d71z)
- **Pulapura, Rohde, Lassiter & Lai (2026), SemDial [prior-notes].** L1 jointly infers threshold and the speaker's assumed listener prior, p_L1(θ,π|u). Unnecessary reasons lowered the inferred prior but did not lower the posterior. — [PDF](https://pragmatics.ppls.ed.ac.uk/~hannah/papers/PulapuraRohdeLassiterLai.semdial.2026.pdf)
- **Kamenica & Gentzkow (2011), "Bayesian persuasion", *AER* 101(6): 2590–2615 [prior-notes].**
  - The sender commits to a signal structure and the receiver updates rationally.
  - I found no linguistic or semantic application to presupposition or markers. The 2025–2026 applications are LLM persuasion: "Verbalized Bayesian Persuasion" (arXiv 2502.01587) and "Make an Offer They Can't Refuse" (arXiv 2510.13387). The latter has the persuader narrate sender types so the persuadee can update.

  — [DOI](https://doi.org/10.1257/aer.101.6.2590); [arXiv 2502.01587](https://arxiv.org/pdf/2502.01587); [arXiv 2510.13387](https://arxiv.org/html/2510.13387v1)
- **Name checks.** Searches for an "Oktar et al." vigilance or biased-speaker RSA paper found only Oktar, Lombrozo & Griffiths on aggregated opinion (Q2). I found no Oktar/Sumers/Griffiths persuasion-RSA paper. — [Oktar 2024](https://doi.org/10.1177/09567976241251741)

### Inferences
- **For (i), listener vigilance about speaker bias, adopt the Fang et al. joint L1 with a truth-default prior on ψ.** It is the simplest form with human data and a known failure mode (weak vigilance). Barnett's β-continuous version is the alternative when a graded "goal strength" DV is needed, as in the project's existing data. P(ψ) is the first regime parameter: a truth-default or credulous prior gives the backdoor-like regime, and a uniform or suspicious prior gives the vigilant one.
- **The missing piece is content-specific vigilance.** All these L1s condition on the *whole* utterance, so vigilance cannot differ between ja's NAI claim and p within one utterance. A minimal extension makes the likelihood factorise over content layers and lets each layer pass through the speaker model with its own weight ω_layer:
  - P_L(w | u) ∝ P(w) · ∏_layers [P_S1(layer | w, ψ)]^{ω_layer} · [P_lit(layer | w)]^{1−ω_layer}
  - ω = 1 means fully vigilant reasoning about why the speaker said it. ω = 0 means literal or accommodating update.
  - Backdoor: ω_NAI ≈ 0 and ω_AI ≈ 1. Vigilance: ω_NAI = ω_AI.
  - This is a tempered-likelihood construction, my proposal. It is related to the S&T back-off exponent exp(−KL/τ) used in prototype v1 and to Anderson's learning rates (Q4).
- **Meta-vigilance is not optional in the vigilant regime.** If speakers choose encoding strategically (Lorson 2022, Q5; Pinker 2008, Q1), then in Fang/Barnett logic the *choice of ja over bekanntlich or bare* is evidence about ψ. A fully vigilant L1 must include encoding choice in S1's action space. The backdoor regime is then "the listener ignores encoding as evidence about ψ and does not scrutinise NAI content".
- **Expect small effects.** Fang et al. (2026) and Pulapura et al. (2026) both show weak vigilance in comprehension, and Barnett et al. show it only under explicit persuasive framing. Experiments should therefore make speaker bias salient (a known advocate vs. a neutral speaker) to give the vigilance regime a chance to show.

### Gaps
- I found no RSA model where at-issue status modulates the strength of speaker-type inference.
- I found no RSA application of Kamenica–Gentzkow to natural-language encoding choice.
- I did not read the Ransom et al. 2017 equations or Vignero's bias parameterisation in full.

---

## Q4. Formal models of accommodation and presupposition update; CG acceptance vs. belief

### Takeaway
RSA accommodation models (Qing et al. 2016; Warstadt 2022; Scontras & Tonhauser 2025; He & Kaiser 2025) treat accommodation as **inference about the speaker's CG**, P(C | u). None separates *accepting into the CG* from *believing*. Anderson (2021) does separate them, with distinct learning rates for CG and private belief, but has no speaker-type inference. Stalnaker's acceptance and Asher & Lascarides' safety/credibility give the conceptual basis for the split.

He & Kaiser (2025) is the closest formal analogue to the ja-in-new-context problem. When an utterance presupposes something unexpected, the listener can either revise the CG (a "wonky world") or lower their estimate of speaker rationality.

### Cited Findings
- **He & Kaiser (2025), "Irrational speaker or wonky world: Modeling prior revision and prior update", Proc. CogSci 47: 6192 [abstract; full paper not extracted].**
  - Three RSA extensions: "revising the listener's belief of common ground, adjusting the listener's belief of speaker rationality, and doing both simultaneously".
  - Findings: "(i) contra prior findings, low utility does not always trigger the expected extra inferences, but high utility does, (ii) higher utility is associated with higher speaker rationality, and (iii) our combined model predicts that lower speaker rationality and lower wonkiness co-occur."
  - A related NAACL 2025 workshop paper is "Modeling Pragmatic Accommodation: A [Rational, Irrational] Speaker in a [Wonky, Normal] World" (Kaiser, He and co-authors).

  — [escholarship](https://escholarship.org/uc/item/8pn150pf); [Underline](https://underline.io/lecture/117820)
- **Warstadt (2022), Amsterdam Colloquium [prior-notes].**
  - L1(w,C|u,Q) ∝ S1·P(Q|w,C)·P(w|C)·P(C).
  - A listener accommodates p where "the speaker's utterance has higher utility if p is in the common ground". Speakers and listeners have "separate models of the common ground".
  - Limitation: "great freedom to accommodate anything that might increase the utility". The world prior must rein this in.

  — [EasyChair](https://easychair.org/publications/preprint/WZwz8)
- **Scontras & Tonhauser (2025), SuB 29 [prior-notes].**
  - L1(w,A|u,Q) ∝ S1(u|w,A,Q)P(w)P(A).
  - A wonky-world-style back-off resamples in proportion to e^{−KL(posterior‖prior)}. The prototype's v1 reuses this as a scrutiny route.

  — [SuB](https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/view/1286)
- **Anderson (2021), SCiL [prior-notes].**
  - The CG is a distribution over worlds, substituted for the RSA prior.
  - CG ← CG + lr·(posterior − CG), with lr = 0.2. The listener's beliefs are updated with a separate learning rate.
  - "Listeners sometimes accept an assertion while privately disagreeing. A lower learning rate for belief updates models this". A skeptical listener has lr = 0.05.
  - There is a null utterance, and speaker and listener have separate CG copies.

  — [ACL Anthology](https://aclanthology.org/2021.scil-1.22/)
- **Stalnaker (2002), "Common ground", *L&P* 25: 701–721 [abstract/secondary].**
  - The CG is defined by iterated *acceptance*, not belief. p is common ground iff it is commonly accepted. The default setting of acceptance is belief, but information can be accepted "for the needs of the conversation" without being believed.
  - Abbott (2008) objects that Stalnaker's 2002 two-stage process adds presupposed content to the CG *before* acceptance or rejection of the utterance. That makes presupposition hard to distinguish from assertion.
  - Simons (2003) reads Stalnakerian accommodation as driven by speakers' interest in removing differences among presuppositions.

  — [Stalnaker PDF (UChicago course copy)](https://semantics.uchicago.edu/kennedy/classes/f09/semprag1/stalnaker02.pdf); [Abbott 2008 PhilPapers](https://philpapers.org/rec/ABBPAC); [Simons, Phil. Studies](https://www.cmu.edu/dietrich/philosophy/docs/simons/presup-accom.philstud.pdf)
- **Lassiter (2012), "Presuppositions, provisos, and probability", *S&P* 5(2) [abstract].** Presuppositions are "conditions on conversational participants' probabilistic epistemic states" rather than on sets of worlds. This derives proviso data without conditional strengthening. — [S&P](https://semprag.org/index.php/sp/article/view/sp.5.2)
- **Qing, Goodman & Lassiter (2016), CogSci [prior-notes].** The listener jointly infers the world and the speaker's CG (a set) for change-of-state verbs. This is the origin of the architecture. — [PDF](https://cocolab.stanford.edu/papers/QingGoodmanLassiter2016-Cogsci.pdf)
- **Grove & White: probabilistic dynamic semantics (PDS) [abstract].**
  - A book and code library, "Probabilistic Dynamic Semantics", taught at NASSLLI and ESSLLI 2025, with applications to factivity and vagueness.
  - The companion paper (lingbuzz 007450, *Natural Language Semantics*) finds that **discrete** projection models fit Degen & Tonhauser (2021) data better than gradient ones.
  - I did not locate a PDS treatment of accommodation vs. belief or of not-at-issue update.

  — [pds repository](https://ithub.global.ssl.fastly.net/probabilistic-dynamic-semantics/pds); [lingbuzz 007450](https://lingbuzz.net/lingbuzz/007450/current.pdf); [Rochester news](https://sas.rochester.edu/lin/news/index.html)
- **Lombardi Vallauri (2021), "Presupposition, attention and cognitive load", *Frontiers in Communication* 6: 610807, and related work [abstract].**
  - The claim is that presuppositions and topics induce shallower processing and lower epistemic vigilance, which is exploitable for persuasion.
  - Behavioural evidence shows reduced attention to presupposed content. Neurophysiological evidence shows *greater* processing cost.
  - The proposed reconciliation: effort spent on accommodation diverts resources from vigilance.

  — [Frontiers PDF](https://www.frontiersin.org/journals/communication/articles/10.3389/fcomm.2021.610807/pdf)
- **Masia et al. (2023), "Recalling presupposed information" [abstract].** Asks why superficially processed presupposed content still affects beliefs. — [ZHAW PDF](https://digitalcollection.zhaw.ch/bitstream/11475/29586/2/2023_Masia-etal_Recalling-presupposed-information.pdf)

### Inferences
- **For (iii), separating CG update from belief, adopt Anderson's two-rate scheme but make the rates content- and source-dependent:**
  - CG_L ← (1−κ_enc)·CG_L + κ_enc·P_L1(· | u). The κ (acceptance, "safety") rate is high for NAI (imposition) and conditional on non-challenge for AI (proposal).
  - B_L ← (1−η_enc)·B_L + η_enc·P_L1^{vig}(· | u). The η (belief, "credibility") rate passes through the vigilant L1.
  - Backdoor: a CG→belief leak, B_L ← B_L + λ_leak·(CG_L − B_L), with λ_leak > 0 for NAI content. This is "acceptance becomes belief", Stalnaker's default setting.
  - Vigilance: λ_leak = 0, and belief changes only through the credibility channel.
  - This makes Asher & Lascarides' safety/credibility distinction a pair of parameters. It also yields a *third* DV, beyond goal strength and adoption: "Is p now treated as shared in this conversation?" (CG acceptance) vs. "Do you believe p?" (belief).
- **He & Kaiser's "CG revision vs. speaker irrationality" trade-off is the right listener choice for ja-in-new-context.** On hearing *ja p* when they did not know p, the listener can:
  - (a) revise CG: "apparently it is common knowledge, I'm out of the loop", which is a backdoor-like accommodation;
  - (b) downgrade the speaker's rationality or cooperativity: "they misjudge what I know", or, in the vigilance regime, "they are strategically presenting p as shared".

  Their finding that low rationality and low wonkiness co-occur suggests the two explanations compete. That predicts a *negative* correlation between CG-acceptance ratings and speaker-trust ratings across participants. This is a testable individual-differences signature.
- **The Lombardi Vallauri evidence is mixed** (behavioural reduction of attention vs. increased neural cost). A pure "backdoor" with λ_leak = 1 for NAI is therefore unlikely empirically. The model should estimate λ_leak rather than assume it.

### Gaps
- I could not extract the equations of He & Kaiser (2025): the PDF text layer contained only the abstract page.
- I found no PDS paper on not-at-issue or CG-vs-belief update.
- I found no RSA accommodation model fitted to *belief-change* (adoption) DVs. All are fitted to projection ratings.
- A search summary reported Giunta, Roccaforte, Pouscoulous & Lombardi Vallauri (2025, *Folia Linguistica*). In a mistake-recognition task, focal vs. topical status reportedly did not affect immediate recognition and affected one-week memory only for definite descriptions. I could not locate a stable URL for the paper, so this is unverified.

---

## Q5. Models where at-issue vs. not-at-issue status changes how content updates beliefs or how challengeable it is

### Takeaway
Dynamic-semantic models encode the AI/NAI asymmetry categorically:
- **AnderBois, Brasoveanu & Henderson:** NAI appositives *impose* on the context set, while AI content is *proposed* and enters only on acceptance.
- **Murray (2014):** NAI evidential content "directly updates the common ground".
- **Farkas & Bruce (2010):** AI content goes on the Table for confirmation.

Experiments show presupposed or NAI content is challenged less often but *can* be challenged (Lorson 2022), and that speakers use *know* strategically in uncooperative settings. I found **no probabilistic Table model** and no model that gives NAI content a graded challenge cost.

### Cited Findings
- **AnderBois, Brasoveanu & Henderson, "At-issue proposals and appositive impositions in discourse", *Journal of Semantics* (advance access 2013, DOI 10.1093/jos/fft014) [abstract].**
  - The context set is a distinguished propositional variable p_cs. "Appositives directly impose their content on the CS by eliminating possible values assigned to p_cs", whereas at-issue material "introduces a new propositional discourse referent", and p_cs "is updated with that content only if the addressee accepts it."
  - Citation detail conflict: search summaries give vol. 30(4) 2013 and 2015. I believe the print issue is 32(1): 93–138 (2015), but I did not verify this.

  — [Arizona record](https://experts.arizona.edu/en/publications/at-issue-proposals-and-appositive-impositions-in-discourse/); [oa.mg/DOI](https://oa.mg/work/10.1093/jos/fft014)
- **Murray (2014), "Varieties of update", *Semantics & Pragmatics* 7(2): 1–53 [abstract].**
  - "Not-at-issue information directly updates the common ground. The illocutionary mood of a sentence structures the context." At-issue content is a propositional discourse referent.
  - Applied to Cheyenne evidentials, English evidential parentheticals and appositives.
  - Her 2010 dissertation: NAI content is "added directly to the common ground, without negotiation", while at-issue content is "proposed … up for negotiation".

  — [S&P](https://semprag.org/index.php/sp/article/view/sp.7.2); [DOI](https://doi.org/10.3765/sp.7.2)
- **Farkas & Bruce (2010), "On reacting to assertions and polar questions", *Journal of Semantics* 27(1): 81–118 [DOI-only].** The Table holds the issue raised by an assertion. The speaker's commitment goes into DC_S. The proposition joins the CG only once the addressee confirms, which leaves the Table empty. — [DOI](https://doi.org/10.1093/jos/ffp010)
- **Lorson (2022), *Choosing to presuppose: strategic uses of presupposition triggers*, PhD thesis, Edinburgh [abstract].**
  - "Relevant material can be challenged directly by a later speaker whether it is asserted or presupposed". "presenting it as presupposed may reduce how often it is challenged."
  - Speakers used *know* "more often, and at lower estimated degrees of belief, in uncooperative settings than in cooperative ones".
  - Presupposing may help when speakers want to keep a topic from further discussion. However, "Listeners, however, did not appear to factor this strategy into their judgments of the speaker's degree of belief". In other words, the listener showed no meta-vigilance about strategic presupposition.

  — [Edinburgh Research Archive](https://era.ed.ac.uk/handle/1842/39477)
- **Mazzarella, Reinecke, Noveck & Mercier (2018), *J. Pragmatics* 133: 15–27 [prior-notes].** When content proved false, implying it cost less trust than asserting or presupposing it. Presupposing was judged as committal as asserting. — [accepted MS](https://libra.unine.ch/bitstreams/5cda190d-55c9-49eb-9e97-d526a6f4f540/download)
- **Cheng, Hawkins & Jurafsky (2026), arXiv 2601.04435 [abstract].**
  - Three factors from human accommodation research also shape LLM accommodation vs. challenge: **at-issueness, linguistic encoding, and source reliability**.
  - Adding "wait a minute" (the classic NAI challenge) improves challenge of false presuppositions "while preserving low false-positive rates".
  - This is an empirical LLM paper, not a formal model.

  — [arXiv](https://arxiv.org/abs/2601.04435)
- **Degen & Tonhauser (2025), *Glossa Psycholinguistics* [prior-notes].** Prior beliefs and at-issueness are independent modulators of projection for 17 of 20 predicates. — [DOI](https://doi.org/10.5070/G6011.20798)
- **Probabilistic Table models.** A targeted search found none. The closest probabilistic update proposals are Lassiter (2012) and Goldstein & Santorio's "hyperconditionalization" for epistemic modals. Neither concerns the at-issue status of content. — [Goldstein OA](https://acuresearchbank.acu.edu.au/download/a74e63d05aace21bb962bed37fd55f6b76c9a1a938c5bc27883d02d4868e9bc0/390463/OA_Goldstein_2021_Probability_for_epistemic_modalities.pdf)

### Inferences
- **For (ii), the cost of challenging NAI content, a minimal probabilistic Table is:**
  - AI content enters CG only if not challenged, with P(challenge_AI | u) = σ(λ_c·[ΔV_reject(u) − c_AI]).
  - NAI content enters CG by imposition unless a "Moment mal" challenge is made, with P(challenge_NAI | u) = σ(λ_c·[ΔV_reject(u) − c_NAI]) and **c_NAI > c_AI**.
  - ΔV_reject is the listener's expected gain from keeping the claim out of the CG. It is high when B_L(claim) is low or the inferred bias is high.
  - This is Pinker's L_h/L_c threshold logic (Q1) transplanted to the listener. It also gives AnderBois et al.'s imposition/proposal and Murray's direct/negotiated update a graded form: imposition is the limit c_NAI → ∞, and proposal is c_AI → 0.
- **Lorson's null result on listener meta-vigilance and Fang et al.'s weak vigilance converge.** Default parameter regimes should be near the backdoor end. Experiments must create conditions in which vigilance is incentivised, for example a known advocate or a stake in accuracy.
- **Mazzarella et al.'s finding gives an independent DV that discriminates encodings: retrospective trust after p is revealed false.** If *ja* is treated as committal, like presupposition, trust loss after falsification should equal *bekanntlich*'s. If *ja* behaves like implicature, trust loss is smaller. This tests the "deniability" reading of ja directly, and Asher & Lascarides (Q1) predict equal commitment.

### Gaps
- I found no formal probabilistic version of the Table model and no model with graded NAI challenge costs.
- I did not read Murray (2014) or AnderBois et al. in full this session; their update operators are summarised from abstracts.
- I found no experiment on challengeability of German modal particles (*ja*, *doch*) versus sentence adverbs (*bekanntlich*).

---

## Q6. Synthesis: which equations to adopt, and what is genuinely new in a model of *ja* vs. *bekanntlich*

### Takeaway
*(Inference throughout; source equations are cited in Q1–Q5.)*

A model that discriminates "backdoor" from "vigilance" needs three components, each of which exists separately in the literature:
- **(i) A vigilant L1 over speaker type.** Use Fang et al.'s ψ or Barnett's β, with a truth-default prior and BH/Olsson reliability for the consensus report.
- **(ii) An encoding-specific challenge and acceptance stage.** This is a probabilistic Table with c_NAI > c_AI, built on Pinker-style thresholds and AnderBois/Murray imposition.
- **(iii) Separate CG and belief updates.** Use Anderson's two learning rates, with Asher & Lascarides' safety ≠ credibility and Stalnaker's acceptance.

What no existing model does, and what is therefore new:
- route the *same* meta-CG claim through either channel depending on encoding;
- make the content of the claim *about the CG itself*, which turns ja's dyadic claim into hearer-verifiable testimony and bekanntlich's community claim into aggregated-opinion evidence;
- let speakers choose encoding in anticipation of the listener's regime.

### Cited Findings
- Component sources:
  - Vigilant L1: Fang et al. 2026 ([escholarship](https://escholarship.org/uc/item/5804m2tm)); Barnett et al. 2022 ([DOI](https://doi.org/10.1162/opmi_a_00061)).
  - Reliability: Bovens & Hartmann / Olsson via Merdes et al. 2021 ([PDF](https://eprints.bbk.ac.uk/id/eprint/31658/4/31658a.pdf)).
  - Consensus likelihood: Oktar et al. 2024 ([DOI](https://doi.org/10.1177/09567976241251741)).
  - Threshold-based deniability: Pinker et al. 2008 ([PDF](https://scholar.harvard.edu/sites/scholar.harvard.edu/files/pinker/files/pnas_logic_of_indirect_speech.pdf)).
  - Safety vs. credibility: Asher & Lascarides 2013 ([S&P](https://semprag.org/article/view/2820)).
  - CG/belief learning rates: Anderson 2021 ([ACL](https://aclanthology.org/2021.scil-1.22/)).
  - Imposition/proposal: AnderBois et al. ([DOI](https://oa.mg/work/10.1093/jos/fft014)); Murray 2014 ([DOI](https://doi.org/10.3765/sp.7.2)).
  - CG revision vs. speaker irrationality: He & Kaiser 2025 ([escholarship](https://escholarship.org/uc/item/8pn150pf)).
  - Strategic presupposing, and challengeability: Lorson 2022 ([ERA](https://era.ed.ac.uk/handle/1842/39477)).
- The existing prototype (v1) already finds that scrutinising only at-issue content yields lower adoption for *bekanntlich*. The mechanism is the at-issue status of Known_G, and it is controlled by the back-off temperature τ. — `modeling/cg_rsa_prototype/README.md` (local)

### Inferences
**A. Proposed architecture.** All of this is my construction.

1. **Latent variables.**
   - World: p (truth), g (p is community knowledge), h (the hearer already knew p).
   - Speaker type ψ ∈ {informative, persuasive⁺}, or β ∈ [0,1].
   - Listener states: CG_L (a distribution over w) and B_L (private belief).
2. **Utterances.** null, bare p, *ja p* (AI: p; NAI: "p ∈ CG", i.e. h = 1 from the speaker's perspective), *bekanntlich p* (AI: p ∧ g).
3. **Speaker.**
   - S1(u | w, CG_S, ψ) ∝ exp(α[β·log L0(w|u) + (1−β)·argstr(u) − cost(u)]) · 𝟙[truthful at-issue]. This is the Carcassi/Barnett form.
   - Truthfulness for NAI content is *soft* (ε_NAI > ε_AI). This captures the intuition that speakers are less accountable for NAI content. It is the speaker-side counterpart of c_NAI > c_AI.
   - An optional S2 adds Barnett's −w_c·E[β | u] bias-appearance cost. This produces strategic encoding choice.
4. **Listener, three stages.**
   - **(a) Interpretation, layer-wise tempered:** P_L(w, ψ | u) ∝ P(w)P(ψ)·∏_ℓ S1_ℓ(·)^{ω_ℓ}·Lit_ℓ(·)^{1−ω_ℓ}.
   - **(b) Acceptance/challenge (Table):** P(challenge_ℓ) = σ(λ_c[ΔV_ℓ − c_ℓ]). If unchallenged, CG_L ← mix(CG_L, P_L, κ_ℓ).
   - **(c) Belief/adoption:** B_L ← mix(B_L, P_L^{vig}, η) + λ_leak·(CG_L − B_L). Adoption = softmax over actions on E_{B_L}[value], following Sumers et al.
5. **Regimes.**
   - **Backdoor:** ω_NAI ≈ 0, high c_NAI, λ_leak > 0, credulous P(ψ).
   - **Vigilance:** ω_NAI = ω_AI = 1, λ_leak = 0, and encoding choice treated as evidence about ψ.
   - Intermediate fits estimate (ω_NAI, λ_leak) per participant.

**B. Discriminating predictions.** These are qualitative, before simulation.
- **Speaker-bias manipulation.** With a known advocate vs. a neutral speaker:
  - Backdoor predicts the *ja > bekanntlich* adoption gap *grows*, since only bekanntlich's claim is discounted.
  - Vigilance predicts the gap shrinks or reverses, since both are discounted and *ja*'s strategic encoding is additionally suspicious.
- **Hearer-knowledge manipulation** (h = 0: the hearer demonstrably did not know p):
  - Under vigilance, ja's NAI claim is self-falsified, which lowers speaker reliability (BH P*(REL) falls) and lowers adoption below bare.
  - Under the backdoor, the claim is accommodated: the CG is revised (He & Kaiser's wonky route) and adoption is ≥ bare.
  - The prototype's P5 interaction (a larger gap when p is new) should therefore *flip sign* between regimes for *ja*. That makes it the cleanest test.
- **CG vs. belief DVs.**
  - Backdoor predicts CG-acceptance ≈ belief for *ja*.
  - Vigilance predicts CG-acceptance > belief: accepted without being believed (Anderson's skeptical listener; safe but not credible).
- **Challenge DV.** "Würden Sie widersprechen?" or a forced choice among "Moment mal, das wusste ich nicht", "Das stimmt nicht" and "no objection":
  - lower for *ja* in both regimes (c_NAI > c_AI);
  - under vigilance, more likely to target the speaker's motive.
- **Retrospective trust after falsification** (Mazzarella paradigm). Equal trust loss for *ja* and *bekanntlich* means NAI is committal (consistent with Asher & Lascarides safety). Smaller loss for *ja* means deniability.

**C. What is genuinely new relative to all models surveyed.**
1. **Encoding-dependent routing of identical content.** Testimony models (Q2) and RSA vigilance models (Q3) treat a report as one proposition evaluated uniformly. Dynamic semantics (Q5) has categorical imposition but no belief or vigilance. Combining graded, encoding-specific scrutiny with speaker-type inference is new.
2. **Meta-CG content.**
   - The marker's content concerns the CG itself. ja makes a dyadic claim that the hearer can check against their own knowledge. bekanntlich makes a community claim, which is aggregated-opinion evidence subject to independence and illusion-of-consensus effects.
   - No existing accommodation model (Qing, Warstadt, S&T, He & Kaiser) has utterances whose conventional content *is* a claim about P(p ∈ CG).
   - Pinker's common-knowledge corollary is the only formal-adjacent treatment of "making shared knowledge public". It concerns relationship negotiation, not belief.
3. **Strategic encoding plus a listener regime.** Pinker/Lee and Lorson model a speaker choosing indirectness under uncertainty about hearer type. RSA vigilance models a listener inferring speaker type. Closing the loop yields an equilibrium in which a backdoor is exploitable only while listeners do not treat encoding as evidence. That predicts population-level instability, an open question for multi-turn or repeated designs (Anderson's loop).
4. **Identifiability warning.**
   - Fang et al. (2026) could not distinguish listener models on belief ratings alone. Carcassi et al. (2026) and Pan & Degen (2023) had to fix or free-fit parameters.
   - The regime parameters (ω_NAI, λ_leak, c_NAI, P(ψ)) are probably not jointly identifiable from a single adoption slider. The design should include at least CG-acceptance, belief/adoption, speaker-trust or goal, and challenge DVs, crossed with speaker-bias and hearer-knowledge manipulations.
   - A sensible simplification is to collapse ω_NAI and λ_leak into one "backdoor index" for the first experiment.

### Gaps
- No surveyed model has been simulated with the proposed layer-wise tempering. The sign predictions in B are reasoned, not computed, and should be checked in `modeling/cg_rsa_prototype/` before preregistration.
- Empirical anchors for c_NAI vs. c_AI in German (*ja* vs. *bekanntlich*) do not exist. Lorson's (2022) English *know* results are the closest.
- Whether *bekanntlich*'s community claim is processed as aggregated opinion (Oktar-style N) or as a single expert-like report (BH-style reliability) is an open empirical question. The two predict different sensitivity to stated group size ("bekanntlich" vs. "wie alle Experten wissen").
