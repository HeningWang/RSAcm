"""Build v5 of the October 2026 RSAcm meeting deck: a standalone talk with motivation and theory.

v3 added the knowledge/belief distinction; v4 one slide per principle and the pragmatic listener;
v5 the implementation, conclusions and scope of the comparison between readings of ja.

v1 (build_deck_v1.py, rsacm_meeting_2026-10.html) is kept for provenance.
Inputs: csp_anchor.css, deck_common.py, figures/*.png (make_slide_figures.R),
writing/abstract/overview.png and the norming/production plots of the LE 2026 abstract.
Output: rsacm_meeting_2026-10_v5.html (single self-contained file); earlier versions are kept.

Usage (from this directory):  python3 build_deck.py
"""

from __future__ import annotations

from deck_common import HERE, ROOT, Deck, band, img, rail_note, references_pages

OUT = HERE / "rsacm_meeting_2026-10_v5.html"
FIG = HERE / "figures"
IMAGES = {
    "overview": ROOT / "writing" / "abstract" / "overview.png",
    "norming": ROOT / "analysis" / "norming_exp" / "plots" / "norming_topic_means.png",
    "production": ROOT / "analysis" / "production_exp" / "plots" / "fig17c_facet_by_marker.png",
    "comp": FIG / "comp_means.png",
    "loto": FIG / "contrast_loto.png",
    "mechanism": FIG / "mechanism.png",
    "heldout": FIG / "heldout.png",
    "n4": FIG / "n4.png",
}


def ex(num: str, sentence: str, gloss: str = "", label: str = "", context: str = "") -> str:
    ctx = f'<span class="c">{context}</span>' if context else ""
    gl = f'<span class="g">{gloss}</span>' if gloss else ""
    return (f'<div class="exr"><span class="n">({num})</span>'
            f'<span class="s">{ctx}{sentence}{gl}</span><span class="lab">{label}</span></div>')


def figure(key: str, alt: str, size: str = "") -> str:
    return f'<div class="fig {size}">{img(IMAGES[key], alt)}</div>'


def rail(key: str, alt: str, notes: list[str]) -> str:
    return (f'<div class="rail"><div>{img(IMAGES[key], alt)}</div>'
            f'<div class="rail-notes">{"".join(notes)}</div></div>')


def verdict(good: str, gap: str) -> str:
    return (f'<div class="verdict"><div class="good"><b>What it explains</b>{good}</div>'
            f'<div class="gap"><b>What it leaves open</b>{gap}</div></div>')


def spine(items: list[tuple[str, str]], tight: bool = False) -> str:
    rows = "".join(f'<div class="spine-item"><b>{h}</b>{t}</div>' for h, t in items)
    return f'<div class="spine{" tight" if tight else ""}">{rows}</div>'


def part_motivation(d: Deck) -> None:
    d.section("Motivation")
    d.content(
        "Claims about knowledge status", "Speakers often comment on the status of a premise, not only on the world",
        '<div class="exl">'
        + ex("1", "<mark>As we all know</mark>, smoking causes cancer.", label="community")
        + ex("2", "<mark>Of course</mark>, the new policy failed.", label="obviousness")
        + ex("3", "<mark>As far as I know</mark>, the shop closes at six.", label="speaker")
        + '</div><p class="statement">The proposition stays the same. The added words make a claim about '
        '<span class="accent">who knows it</span> and <span class="accent">how settled it is</span>.</p>',
        "Kroll &amp; Roberts (2019)")
    d.content(
        "German consensus markers", "Three ways of presenting the same premise in support of a recommendation",
        '<div class="exl">'
        + ex("4a", "Der Klimawandel wird <mark>ja</mark> durch menschliche Aktivitäten verursacht.",
             "Climate change is, as you know, caused by human activity.", "ja",
             "A speaker wants the listener to give up flying:")
        + ex("4b", "Der Klimawandel wird <mark>bekanntlich</mark> durch menschliche Aktivitäten verursacht.",
             "Climate change is, as is well known, caused by human activity.", "bekanntlich")
        + ex("4c", "Der Klimawandel wird, <mark>soviel ich weiß</mark>, durch menschliche Aktivitäten verursacht.",
             "Climate change is, as far as I know, caused by human activity.", "soviel ich weiß")
        + '</div><div class="bands tight">'
        + band("ja · unstressed particle", "presents p as shared between speaker and addressee; no English equivalent")
        + band("bekanntlich · sentence adverb", "states that p is known in a wider community", "red")
        + band("soviel ich weiß · hedge", "restricts p to the speaker’s own knowledge", "opal")
        + "</div>",
        "Zimmermann (2011); Kaufmann &amp; Kaufmann (2012)", label="markers")
    d.content(
        "Three motivations", "Consensus markers sit where social reasoning, persuasion and semantic theory meet",
        '<div class="bands">'
        + band("Social reasoning",
               "Information about consensus is evidence in its own right, and messages about a scientific "
               "consensus shift both perceived consensus and personal belief. Listeners must evaluate claims "
               "about what others believe.", "green")
        + band("Persuasion",
               "Presenting a premise as already shared is a familiar persuasive device in political and "
               "advertising language. It is unclear why it works and when it backfires.", "red")
        + band("Semantic theory",
               "ja leaves the truth conditions of p unchanged, yet it changes felicity, rejection and belief. "
               "Standard truth-conditional semantics has no place for such meaning.")
        + "</div>",
        "Bovens &amp; Hartmann (2003); van Stekelenburg et al. (2022); Sbisà (1999); Gutzmann (2015)")


def part_background(d: Deck) -> None:
    d.section("The phenomenon")
    d.content(
        "Common ground", "The information that conversational partners mutually take for granted",
        '<div class="bands">'
        + band("Common ground",
               "the set of propositions the interlocutors mutually accept; an assertion proposes to add a "
               "new proposition to it")
        + band("Content vs. management",
               "some expressions add content; others signal how content relates to what is already shared. "
               "ja and bekanntlich belong to common ground management.", "gold")
        + band("Personal vs. communal",
               "personal common ground rests on shared experience between two people; communal common "
               "ground on membership in a community", "opal")
        + '</div><div class="exl">'
        + ex("5", "Peter ist Arzt. → adds p &nbsp;&nbsp;|&nbsp;&nbsp; Peter ist <mark>ja</mark> Arzt. → adds p and marks it as shared",
             "Peter is a doctor. | Peter is, as you know, a doctor.")
        + "</div>",
        "Stalnaker (2002); Krifka (2008); Clark (2006); Repp (2013)", label="cg")
    d.content(
        "Knowledge and belief", "Knowing p entails that p is true; believing p does not",
        '<div class="exl">'
        + ex("6a", 'Der Klimawandel ist <mark>bekanntlich</mark> menschengemacht, <span class="jdg">#</span>aber das stimmt nicht.',
             "Climate change is, as is known, man-made, # but that is not true.", "factive")
        + ex("6b", 'Der Klimawandel ist <mark>ja</mark> menschengemacht, <span class="jdg">#</span>aber das stimmt nicht.',
             "Climate change is, as you know, man-made, # but that is not true.", "factive")
        + ex("6c", '<mark>Viele glauben</mark>, dass der Klimawandel menschengemacht ist, aber das stimmt nicht.',
             "Many believe that climate change is man-made, but that is not true.", "non-factive")
        + '</div><div class="bands tight">'
        + band("Knowledge expressions", "ja (‘as you know’), bekanntlich (from bekannt ‘known’), soviel ich weiß "
               "(‘as far as I know’): the speaker is committed to p", "")
        + band("Belief expressions", "viele glauben (‘many believe’), angeblich (‘allegedly’), ich bin überzeugt "
               "(‘I am convinced’): an attitude is reported, p itself may be false", "opal")
        + "</div>",
        label="know_believe")
    d.content(
        "Two notions of common ground", "Shared knowledge and shared acceptance, and how each is built",
        '<div class="duo"><div><h3>Common knowledge</h3>'
        '<p>p is true, everyone knows p, everyone knows that everyone knows p, and so on.</p>'
        '<p>Built from shared evidence: physical co-presence, linguistic co-presence, community membership. '
        'It is factive, so a false p cannot be common knowledge.</p></div>'
        '<div><h3 class="alt">Common ground as acceptance</h3>'
        '<p>The propositions the interlocutors mutually accept for the purposes of the conversation.</p>'
        '<p>Built by assertion and acceptance, or by presupposition and accommodation. Acceptance can fall short of '
        'belief, and belief can fall short of truth.</p></div></div>'
        '<p class="under">A conversation updates what is accepted; consensus markers claim what is known. A claim that p is '
        'known can therefore fail in two ways: p is false, or p is not accepted by those it is said to be known to.</p>',
        "Lewis (1969); Clark &amp; Marshall (1981); Stalnaker (2002); Lewis (1979)", label="cg_notions")
    d.content(
        "Uses of ja", "ja is natural when p is shared, perceivable, or supports another move",
        '<div class="exl">'
        + ex("7", "Peter ist <mark>ja</mark> Arzt, er kann dir helfen.",
             "Peter is a doctor, as you know; he can help you.", "reminder")
        + ex("8", "Es schneit <mark>ja</mark>!", "It’s snowing, look!", "perceivable",
             "Speaker and listener step outside together:")
        + ex("9", "Zieh deine Jacke an, es ist <mark>ja</mark> kalt.",
             "Put your jacket on, it’s cold (as you can feel).", "justification")
        + '</div><p class="under">ja prefers supporting units (evidence, justification, background) over the claim they '
        'support, and adding ja to two clauses raises readers’ choice of a causal connective from 7% to 17%.</p>',
        "Zimmermann (2011); Döring &amp; Repp (2019); Seemann &amp; Scheffler (2025)", label="ja_fits")
    d.content(
        "Limits of ja", "Four contexts in which ja is odd or cannot be targeted directly",
        '<div class="exl">'
        + ex("10", '<span class="jdg">#</span>Ich habe <mark>ja</mark> eine Tochter.',
             "I have a daughter, as you know.", "news · H2", "Said to a passer-by:")
        + ex("11", 'Wer hat gewonnen? — <span class="jdg">#</span>Bayern hat <mark>ja</mark> gewonnen.',
             "Who won? — Bayern won, as you know.", "wh-answer · H1")
        + ex("12", "Der Zug fällt <mark>ja</mark> aus. — Woher soll ich das wissen? / Nein, …",
             "The train is cancelled, as you know. — How should I know that? / No, … (targets p only)",
             "rejection · H3")
        + ex("13", '<span class="jdg">?</span>Es regnet. &nbsp;vs.&nbsp; Es regnet <mark>ja</mark>.',
             "Both look at the rain: a bare assertion presents the obvious as news.", "redundancy · H5")
        + "</div>",
        "Zimmermann (2011); Döring (2016); Kaufmann &amp; Kaufmann (2012)", label="ja_limits")
    d.content(
        "Strategic uses of ja", "Presenting new information as shared to make a premise hard to attack",
        '<div class="exl">'
        + ex("14", "Wolfgang Schäuble hat <mark>ja</mark> die neuesten Umfragedaten bekanntgegeben.",
             "Wolfgang Schäuble has, as you know, published the latest polling data.", "manipulative · H6",
             "Helmut Kohl, Bundestag speech, as evidence for a claim about public opinion:")
        + '</div><div class="bands">'
        + band("Mechanism (Döring)", "the speaker presents the evidence as shared although the audience may not know it; "
               "the evidence becomes hard to reject, which supports the claim it serves", "red")
        + band("Restriction", "attested with particles about shared knowledge (ja, doch, eben, halt), not with "
               "particles about the speaker’s own knowledge (wohl, schon)", "gold")
        + "</div>",
        "Döring (2016)", label="strategic")
    d.content(
        "ja versus bekanntlich", "Whose common ground each marker appeals to",
        '<div class="exl">'
        + ex("15", 'Zieh deine Jacke an, es ist <mark>ja</mark> kalt. / <span class="jdg">#</span>… es ist <mark>bekanntlich</mark> kalt.',
             "ja can draw on what both experience right now; bekanntlich cannot", "personal CG",
             "Stepping outside into the cold:")
        + ex("16", 'So, wer hat gewonnen? — <span class="jdg">#</span>Bayern hat <mark>ja</mark> gewonnen. / ?… <mark>bekanntlich</mark> gewonnen.',
             "the asker does not know p, so a claim of shared knowledge fails; a community may still know it",
             "communal CG", "Father after the match:")
        + '</div><div class="bands">'
        + band("ja", "speaker and addressee share p (personal or communal)")
        + band("bekanntlich", "a relevant community knows p; the addressee need not belong to it, and the claim "
               "can be challenged directly: Das ist doch gar nicht bekannt!", "red")
        + "</div>",
        "Clark (2006); grammis (IDS)", label="ja_vs_bek")


def part_prior_work(d: Deck) -> None:
    d.section("Previous approaches")
    d.content(
        "Use-conditional analyses", "ja contributes a felicity condition on a separate dimension of meaning",
        '<div class="eq-stack"><div class="eq-display"><span class="eq-label">truth conditions</span>'
        '<span class="math">⟦ja p⟧<sup>t</sup> = ⟦p⟧</span></div>'
        '<div class="eq-display"><span class="eq-label">use conditions</span>'
        '<span class="math">⟦ja p⟧<sup>u</sup> = ✓ &nbsp;iff the speaker believes p is common knowledge or verifiable on the spot</span></div></div>'
        + verdict("why ja does not change truth, why “Nein” targets p alone, and why ja is infelicitous "
                  "where its condition fails (@@ja_limits@@)",
                  "how listeners reason with the condition, how it changes belief, and why it can persuade; "
                  "the condition itself is disputed"),
        "Kratzer (1999); Gutzmann (2015)", label="use_conditional")
    d.content(
        "Competing conditions for ja", "The analyses share intuitions and disagree on the condition",
        '<table class="ledger"><tr><th>Family</th><th>Condition</th><th>Sources</th></tr>'
        '<tr><td><b>Shared knowledge</b></td><td>p is known to the addressee, active common knowledge, or in the CG</td>'
        '<td class="quiet">Thurmair 1989; Karagjosova 2004; Repp 2013; Döring 2016</td></tr>'
        '<tr><td><b>Uncontroversial</b></td><td>p is uncontroversial; anyone who looked would find out</td>'
        '<td class="quiet">Zimmermann 2011; Kaufmann &amp; Kaufmann 2012</td></tr>'
        '<tr><td><b>Disjunctive</b></td><td>p is common knowledge or verifiable on the spot</td>'
        '<td class="quiet">Gutzmann 2015</td></tr>'
        '<tr><td><b>Relational</b></td><td>p is not the answer, but justifies another move</td>'
        '<td class="quiet">Viesel 2015</td></tr></table>'
        '<p class="under">Each family is stated in words or in a categorical formula. None comes with a procedure that '
        'derives graded judgements or effects on belief, so the usage facts alone cannot decide between them.</p>',
        label="conditions")
    d.content(
        "Backgrounding and epistemic vigilance", "Does content presented as given escape the listener’s scrutiny?",
        '<div class="bands tight">'
        + band("Epistemic vigilance", "listeners check communicated information against the source’s reliability "
               "and their own knowledge; on one influential view, presupposed or backgrounded content bypasses this check")
        + band("D2 · persuasion", "presuppositions persuade more than assertions, but only when their content is "
               "new and must be accommodated", "gold")
        + band("D3 · detection", "false presupposed content is detected less often than false asserted content; "
               "the gap shrinks when the source is unreliable", "gold")
        + band("D4 · accountability", "a speaker who presupposed a falsehood is held as accountable as one who "
               "asserted it, and more than one who merely implied it", "gold")
        + "</div>"
        + verdict("why backgrounding can persuade", "“escaping vigilance” is a metaphor; D3 and D4 show "
                  "that vigilance still applies, so a mechanism is missing"),
        "Sperber et al. (2010); Lombardi Vallauri (2021); Thoma et al. (2023); Giunta et al. (2025); Mazzarella et al. (2018)",
        label="vigilance")
    d.content(
        "Probabilistic pragmatics", "The Rational Speech Act (RSA) framework: listeners and speakers reason about each other",
        spine([
            ("Literal listener L₀",
             "interprets an utterance by its truth conditions and the prior: <span class=\"math\">L₀(w | u) ∝ P(w) · ⟦u⟧(w)</span>"),
            ("Pragmatic speaker S₁",
             "chooses an utterance with a soft preference for what is informative to L₀ and cheap: "
             "<span class=\"math\">S₁(u | w) ∝ exp(α [log L₀(w | u) − C(u)])</span>"),
            ("Pragmatic listener L₁",
             "inverts the speaker with Bayes’ rule: <span class=\"math\">L₁(w | u) ∝ P(w) · S₁(u | w)</span>"),
            ("Example: “some”",
             "a speaker who saw all would have said “all”, so L₁ infers “some but not all” from “some”"),
        ])
        + '<p class="under">Assumptions are explicit, and predictions are graded and quantitative, so competing '
        'semantic proposals can be compared on data.</p>',
        "Frank &amp; Goodman (2012); Goodman &amp; Stuhlmüller (2013); Degen (2023)", label="rsa")
    d.content(
        "Common ground in RSA models", "Existing models treat the common ground as something inferred or updated",
        '<div class="bands">'
        + band("Qing et al. 2016", "the listener jointly infers the world and the context the speaker takes for granted; "
               "this explains projection of presupposed content")
        + band("Anderson 2021", "the common ground is a distribution that replaces the world prior; speaker and listener "
               "keep their own copies and update them, with a learning rate and a null utterance")
        + band("Scontras &amp; Tonhauser 2025", "projection of “know” follows from prior beliefs and the question under "
               "discussion, without a lexical presupposition")
        + "</div>"
        + verdict("how common ground is inferred and updated by rational agents",
                  "no utterance makes a claim about the common ground, so ja and bekanntlich have no meaning "
                  "in these models"),
        label="cg_models")
    d.content(
        "Three questions", "From observations to a theory of what the markers mean",
        spine([
            ("Production", "What makes speakers choose soviel ich weiß, ja or bekanntlich?"),
            ("Comprehension", "What do listeners infer from that choice, and are they persuaded?"),
            ("Theory", "What do the markers mean such that these choices and inferences follow, together with "
             "the usage facts (@@ja_fits@@–@@ja_vs_bek@@) and the backgrounding experiments (@@vigilance@@)?"),
        ])
        + '<p class="under">Questions 1 and 2 are answered experimentally (LE 2026); question 3 by the new model.</p>',
        label="questions")


def part_experiments(d: Deck) -> None:
    d.section("Experiments (LE 2026)")
    d.content(
        "Three factors behind marker choice", "Hypothesised drivers of how strongly a premise is presented as settled",
        '<div class="bands">'
        + band("Propositional controversy", "how disputed p is in general: “zebras are striped” vs. "
               "“vaccinations are safe”; measured in a norming study", "opal")
        + band("Pragmatic controversy", "how disputed p is in the currently relevant community: settled among "
               "medical experts, disputed in a divided public; manipulated in the experiments")
        + band("Speaker goal strength", "how much the speaker wants the listener to follow the recommendation q "
               "that p supports; manipulated in production, inferred in comprehension", "red")
        + "</div>",
        "Wang, Guo &amp; Franke (LE 2026)", label="factors")
    d.content(
        "LE 2026 model", "One latent utility scale on which each marker occupies an interval",
        '<div class="eq-big">U(pc, g) = −w<sub>pc</sub> · pc + w<sub>g</sub> · g − w<sub>int</sub> · pc · g</div>'
        + '<div class="bands">'
        + band("Controversy cost", "controversial p → weaker marker", "opal")
        + band("Goal benefit", "strong goal → stronger marker")
        + band("Interaction cost", "pushing consensus under controversy is costly, so the goal effect shrinks", "red")
        + "</div>"
        + '<p class="under">Each marker covers a noisy interval of U, fitted to production choices; a listener inverts '
        'the speaker to infer controversy and goal. Strength order: soviel ich weiß &lt; ja &lt; bekanntlich.</p>',
        label="le_model")
    d.content(
        "Three-step design", "Norming → production (model fitting) → comprehension",
        figure("overview", "Experimental pipeline: cover story, norming, production and comprehension tasks", size="wide"))
    d.content(
        "Norming of propositional controversy", "Topics differ in baseline acceptance, so controversy is graded",
        rail("norming", "Mean acceptance ratings for the eight topics", [
            rail_note("Participants", "N = 102", "how widely is p accepted in society?"),
            rail_note("Most disputed", "nutrition, climate"),
            rail_note("Least disputed", "sleep, exercise"),
            rail_note("Use", "item baseline", "for both main experiments"),
        ]))
    d.content(
        "Production task", "2 × 2 within participants: pragmatic controversy × goal strength, 8 topics",
        '<div class="trial"><span class="ctx">You are talking with someone about vocational training. In your shared '
        'social circle, <b>most people believe</b> that digital skills are indispensable in today’s workplace. You want '
        'to make a suggestion and <b>mention it only briefly</b>.</span>'
        'Digitale Kompetenzen sind ___ unverzichtbar in der heutigen Arbeitswelt. Deshalb solltest du regelmäßig '
        'digitale Weiterbildungsangebote nutzen.'
        '<span class="q">Choose: soviel ich weiß · ja · bekanntlich</span></div>'
        '<p class="under">Example cell: low pragmatic controversy, low goal. N = 80, 16 trials each.</p>')
    d.content(
        "Production results", "Speakers calibrate consensus marking to community agreement and to their goal",
        rail("production", "Marker proportions by pragmatic controversy and goal, empirical and model", [
            rail_note("Goal strength", "+0.28, P(&gt;0) = 1", "stronger goal → stronger marker"),
            rail_note("Pragmatic controversy", "−0.17, P(&lt;0) = .98", "disputed p → weaker marker"),
            rail_note("Interaction", "−0.22, P(&lt;0) = .97", "goal effect shrinks under controversy"),
            rail_note("LE model", "fits all three", "@@le_model@@"),
        ]),
        "Bayesian regression (LE 2026)", label="prod_results")
    d.content(
        "Comprehension task", "Listeners rate the speaker’s goal and their own willingness to follow the advice",
        '<div class="trial"><span class="ctx">Your conversation partner is talking with you about a healthy lifestyle. '
        'In your shared social environment, most people hold the view that regular physical exercise significantly '
        'reduces the risk of cardiovascular disease.</span>'
        'Regelmäßige Bewegung senkt <b>bekanntlich</b> das Risiko für Herz-Kreislauf-Erkrankungen. Deshalb solltest du '
        'sie in deinen Alltag einbauen.'
        '<span class="q">How strongly does the speaker want you to follow the advice? (0–100)<br>'
        'How likely are you to follow this advice? (0–100)</span></div>'
        '<p class="under">Marker (soviel ich weiß · ja · bekanntlich) × pragmatic controversy; N = 80, 640 critical trials.</p>')
    d.content(
        "Comprehension results", "ja and bekanntlich signal the same goal, but bekanntlich persuades less",
        rail("comp", "Observed mean goal and adoption ratings by marker and pragmatic controversy", [
            rail_note("Goal over soviel ich weiß", "+7 to +13", "for both ja and bekanntlich"),
            rail_note("bekanntlich − ja, goal", "−0.6 [−4.0, 2.7]", "no difference"),
            rail_note("bekanntlich − ja, adoption", "−5.8 [−10.9, −0.9]", "credible gap"),
            rail_note("Controversy", "−7.5 on adoption", "across markers"),
        ]),
        "Categorical beta regression, 95% CrI", label="comp_results")
    d.content(
        "Robustness across topics", "The adoption gap survives dropping any topic; the goal difference stays near zero",
        figure("loto", "bekanntlich minus ja for goal and adoption, full data and each dropped topic")
        + '<p class="under">Where the gap occurs (low vs. high controversy) depends on one topic (climate change), so only the '
        'overall gap is claimed.</p>',
        label="robust")
    d.content(
        "The puzzle", "What the experiments leave unexplained",
        '<p class="statement tight">Presenting p as <span class="accent">shared</span> reveals as much persuasive intent as '
        'saying it is <span class="alert">generally known</span>, yet it persuades more.</p>'
        '<div class="bands tight" style="max-width:1070px;margin-left:auto;margin-right:auto">'
        + band("Not intent detection", "listeners attribute the same goal to both markers (@@comp_results@@), so the "
               "difference is not that bekanntlich exposes the persuasive aim", "gold")
        + band("LE account", "“reactance”: listeners discount a consensus claim that exceeds its support; this names the "
               "drop but does not derive it, and its controversy dependence is not robust (@@robust@@)", "gold")
        + band("One scale", "the LE model orders markers by strength; for unseen topics its listener inversion predicts "
               "goals no better than marker offsets (RMSE 4.87 vs. 4.49)", "gold")
        + "</div>",
        label="puzzle")


def part_model(d: Deck) -> None:
    d.section("A model of common ground management")
    d.content(
        "Core idea", "Common ground management as a claim about the common ground",
        '<p class="statement">Consensus markers make ordinary <span class="accent">truth-conditional claims</span> about '
        'the epistemic state of the conversation. Listeners evaluate these claims like any other testimony.</p>'
        '<p class="statement-support">If this is right, the use-conditional diagnostics (@@ja_limits@@) and the '
        'persuasion puzzle (@@puzzle@@) should both follow from general pragmatic reasoning, with no separate '
        'dimension of meaning and no particle-specific mechanism.</p>',
        label="core")
    d.content(
        "Intuition", "Two everyday inferences behind the model",
        '<div class="duo"><div><h3 class="alt">“Everyone knows that X.”</h3>'
        '<p>You have never heard of X. Since you are part of “everyone”, your own ignorance is evidence that X is not '
        'widely known, so the claim is probably false.</p>'
        '<p>The speaker should know what is widely known. A false claim of this kind casts doubt on the speaker.</p></div>'
        '<div><h3>“As you know, X.”</h3>'
        '<p>You did not know X. The speaker misjudged you, which is easy to do: nobody can see into another person’s head.</p>'
        '<p>The failed claim says little about X or about the speaker’s honesty.</p></div></div>'
        '<p class="under">People estimate what a population thinks from their own social sample. The model calls this '
        '<b>self-sampling</b>.</p>',
        "Galesic, Olsson &amp; Rieskamp (2012)", label="intuition")
    d.content(
        "Epistemic landscape", "The state the listener reasons about",
        '<div class="bands">'
        + band("p", "whether the proposition is true")
        + band("c", "the share of the relevant community that accepts (believes) p; truth tracks consensus: "
               "<span class=\"math\">P(p | c) = b₀ + (1 − b₀) c</span>", "red")
        + band("h", "whether the listener already accepted p before the utterance (knew it, if p is true); the listener is a community member: "
               "<span class=\"math\">h ~ Bernoulli(c)</span> (self-sampling)", "green")
        + band("e", "how good the speaker’s evidence is (strong or weak)", "opal")
        + band("access", "the speaker observes c and e and holds a belief about p; the speaker does not observe h", "gold")
        + "</div>",
        "Anderson (2021)", label="landscape")
    d.content(
        "Lexical entries", "Each marker constrains a different component of the landscape",
        '<table class="ledger compact"><tr><th>Utterance</th><th>Truth conditions</th><th>Constrains</th><th>Gloss</th></tr>'
        '<tr><td>bare</td><td class="math">p</td><td>world</td><td class="quiet">p is true</td></tr>'
        '<tr><td>ja</td><td class="math">p ∧ h</td><td>listener</td><td class="quiet">and you know p</td></tr>'
        '<tr><td>bekanntlich</td><td class="math">p ∧ c ≥ θ<sub>b</sub></td><td>community</td><td class="quiet">and p is generally known</td></tr>'
        '<tr><td>soviel ich weiß</td><td class="math">p ∧ e = weak</td><td>speaker</td><td class="quiet">and my evidence is limited</td></tr>'
        '<tr><td>presupposition (auch, wieder)</td><td class="math">p ∧ c ≥ θ<sub>w</sub></td><td>community</td><td class="quiet">and p is established</td></tr>'
        '<tr><td>viele glauben</td><td class="math">c ≥ θ<sub>m</sub></td><td>community</td><td class="quiet">many believe p</td></tr>'
        '<tr><td>null</td><td class="math">—</td><td>—</td><td class="quiet">recommendation only</td></tr>'
        '</table>'
        '<p class="under">ja is shown with its strong reading; the alternative readings follow on slide @@readings@@.</p>',
        label="lexicon")
    d.content(
        "Knowledge and belief in the model", "A knowledge claim is an acceptance claim plus a commitment to p (@@know_believe@@)",
        '<table class="ledger compact"><tr><th>Utterance</th><th>Acceptance conjunct</th><th>Truth conjunct</th><th>Claim type</th></tr>'
        '<tr><td><b>ja</b></td><td class="math">h</td><td class="math">p</td><td>the listener knows p</td></tr>'
        '<tr><td><b>bekanntlich</b></td><td class="math">c ≥ θ<sub>b</sub></td><td class="math">p</td><td>the community knows p</td></tr>'
        '<tr class="ours"><td><b>viele glauben</b></td><td class="math">c ≥ θ<sub>m</sub></td><td class="math">—</td><td>many believe p</td></tr>'
        '<tr><td><b>bare</b></td><td class="math">—</td><td class="math">p</td><td>p is true</td></tr>'
        '</table>'
        + spine([("Acceptance, not knowledge, in the state",
                  "h and c record who accepts p; knowledge is acceptance together with truth"),
                 ("Belief as evidence for truth",
                  "a belief claim reaches p only through the link between consensus and truth, P(p | c)"),
                 ("Two ways to be wrong",
                  "self-sampling checks the acceptance conjunct; evidence about the world checks the truth conjunct")], tight=True),
        "Bovens &amp; Hartmann (2003)", label="model_factive")
    d.content(
        "Readings of ja as model variants", "The disputed condition (@@conditions@@) becomes a set of testable variants",
        '<table class="ledger"><tr><th>Variant</th><th>Entry for ja</th><th>Family</th></tr>'
        '<tr><td><b>strong</b></td><td class="math">p ∧ h</td><td class="quiet">shared knowledge (Karagjosova, Repp, Döring)</td></tr>'
        '<tr><td><b>weak</b></td><td class="math">p ∧ c ≥ θ<sub>w</sub></td><td class="quiet">uncontroversial (Zimmermann; Kaufmann &amp; Kaufmann)</td></tr>'
        '<tr><td><b>disjunctive</b></td><td class="math">p ∧ (h ∨ c ≥ θ<sub>w</sub>)</td><td class="quiet">Gutzmann</td></tr>'
        '<tr><td><b>lexical uncertainty</b></td><td class="math">strong or weak, inferred by L₁</td><td class="quiet">nests both</td></tr>'
        '</table>'
        '<p class="under">No analysis claims that ja is ambiguous. Lexical uncertainty is a device for putting both families '
        'into one model; the comparison then shows which one the data need.</p>',
        "Bergen, Levy &amp; Goodman (2016)", label="readings")
    d.content(
        "Implementation of the readings", "One lexical slot, everything else held fixed",
        spine([
            ("One slot", "ja = p ∧ X; the variants differ only in X: h (strong), c ≥ θ<sub>w</sub> (weak), "
             "h ∨ c ≥ θ<sub>w</sub> (disjunctive)"),
            ("Lexical uncertainty", "a speaker S₁<sup>ℓ</sup> uses one lexicon ℓ, and so does the literal listener she reasons "
             "about; L₁ infers ℓ together with the landscape, the speaker type and the goal"),
            ("Prior over readings", "full model: P(strong) = π, drawn from .2–.8; single-reading variants fix it at 0 or 1; "
             "the disjunctive entry occupies the strong slot"),
            ("Presupposition triggers apart", "auch and wieder are a separate utterance with the weak reading and their own "
             "alternatives; an earlier version that let ja stand in for them wrongly seemed to need the weak reading"),
            ("Same procedure", "same 400 parameter draws, same development filter D1–D4, same held-out criteria for every variant"),
        ], tight=True),
        "Bergen, Levy &amp; Goodman (2016)", label="readings_impl")
    d.content(
        "Four principles", "Standard RSA reasoning plus two general assumptions; nothing specific to particles",
        '<div class="eq-stack">'
        '<div class="eq-display"><span class="eq-label">i · Rational choice</span>'
        '<span class="math">U(u) = (1−β) log L₀(b, c, e | u) + β log L₀(p | u) − C(u)</span>'
        '<span class="eq-note">informativity plus a persuasive goal of weight β (@@rsa@@)</span></div>'
        '<div class="eq-display"><span class="eq-label">ii · Meanings</span>'
        '<span class="math">truth conditions over ⟨p, c, h, e⟩</span>'
        '<span class="eq-note">the lexical entries (@@lexicon@@)</span></div>'
        '<div class="eq-display"><span class="eq-label">iii · Self-sampling</span>'
        '<span class="math">h ~ Bernoulli(c)</span>'
        '<span class="eq-note">the listener’s own knowledge is evidence about consensus (@@intuition@@)</span></div>'
        '<div class="eq-display"><span class="eq-label">iv · Fallible testimony</span>'
        '<span class="math">L₀(w | u) ∝ P(w) ∏<sub>φ ∈ u</sub> [ρ<sub>φ</sub> ⟦φ⟧(w) + 1 − ρ<sub>φ</sub>]</span>'
        '<span class="eq-note">each claim is believed with credence ρ; speakers are honest or deceptive, and L₁ infers which</span></div>'
        "</div>",
        label="principles")
    d.content(
        "Principle i · rational choice", "Speakers trade informativity against a persuasive goal",
        '<div class="eq-stack">'
        '<div class="eq-display"><span class="eq-label">speaker</span>'
        '<span class="math">S₁(u | b, c, e, ψ, β) ∝ exp(α · U(u))</span></div>'
        '<div class="eq-display"><span class="eq-label">utility</span>'
        '<span class="math">U(u) = (1−β) log L₀(b, c, e | u) + β log L₀(p | u) − C(u)</span>'
        '<span class="eq-note">C(u): longer or rarer expressions cost more · α: how strictly the speaker maximises U</span></div></div>'
        '<div class="bands tight">'
        + band("Informativity", "how well a literal listener would recover the landscape as the speaker sees it: her "
               "belief b about p, the consensus c and her evidence e; not h, which she cannot see")
        + band("Persuasion", "how strongly the literal listener believes p after u; the same structure as models of "
               "argumentative strength", "red")
        + band("Goal weight β", "β = 0: a purely informative speaker; larger β: more weight on persuasion; the listener "
               "does not know β and infers it", "gold")
        + band("Needed for", "goal inference (H9, D1) and the production pattern (H8): a literal speaker produces "
               "neither (@@ablation@@)", "green")
        + "</div>",
        "Frank &amp; Goodman (2012)", label="p_choice")
    d.content(
        "Principle ii · meanings over the landscape", "Consensus markers have ordinary truth conditions about epistemic facts",
        '<div class="bands">'
        + band("Commitment", "the contribution of ja and bekanntlich is truth-conditional: it can be true or false, "
               "believed or doubted, like an assertion of p")
        + band("About whom", "bare: the world · ja: the listener · bekanntlich: the community · soviel ich weiß: the "
               "speaker (@@lexicon@@)", "gold")
        + band("No second tier", "that ja cannot be denied with “Nein” follows from what its claim is about, not from a "
               "separate use-conditional dimension (@@use_conditional@@)", "red")
        + band("Checked", "the usage diagnostics already hold for a literal speaker and a literal listener (@@ablation@@)", "green")
        + "</div>",
        label="p_meaning")
    d.content(
        "Principle iii · self-sampling", "The listener is a member of the community that a consensus claim is about",
        '<div class="eq-stack">'
        '<div class="eq-display"><span class="eq-label">self-sampling</span><span class="math">h ~ Bernoulli(c)</span></div>'
        '<div class="eq-display"><span class="eq-label">truth tracks consensus</span>'
        '<span class="math">P(p | c) = b₀ + (1 − b₀) c</span></div></div>'
        '<div class="bands tight">'
        + band("Prior", "if 70% of the community accept p, the listener accepted p beforehand with probability .7")
        + band("Inference", "conversely, the listener’s own knowledge is evidence about c: never heard of p, so p is "
               "probably not widely accepted", "gold")
        + band("Use", "makes bekanntlich checkable against one’s own ignorance (@@intuition@@); makes a claim about "
               "consensus evidence about p", "red")
        + band("Needed for", "without it, D2 (presuppositions persuade only when their content is new) fails in every "
               "draw, and doubt about bekanntlich’s claim falls from .67 to .31", "green")
        + "</div>",
        "Galesic, Olsson &amp; Rieskamp (2012)", label="p_sampling")
    d.content(
        "Principle iv · fallible testimony", "A claim is evidence, not a fact; speakers may be honest or deceptive",
        '<div class="eq-stack"><div class="eq-display"><span class="eq-label">literal listener</span>'
        '<span class="math">L₀(w | u) ∝ P(w) ∏<sub>φ ∈ u</sub> [ρ<sub>φ</sub> ⟦φ⟧(w) + 1 − ρ<sub>φ</sub>]</span></div></div>'
        '<div class="duo"><div><h3>Literal level</h3>'
        '<p>Each conjunct φ is accepted with credence ρ. With ρ = 1, worlds where φ is false are excluded, as in classical '
        'semantics; with ρ &lt; 1 they are only down-weighted by 1 − ρ.</p>'
        '<p>The credence for p is lower when the speaker’s evidence is weak, so soviel ich weiß lowers persuasion.</p></div>'
        '<div><h3 class="alt">Pragmatic level</h3>'
        '<p>Honest speakers weight utterances by how likely they are true given their own information; deceptive '
        'speakers ignore truth.</p>'
        '<p>The listener infers which type spoke. Trust is P(honest), so epistemic vigilance is this posterior.</p></div></div>'
        '<p class="under">Needed for D3 (without reliability inference the region is empty). Source of the core contrast: '
        'a false consensus claim suggests deception, a false “you know p” an honest error (@@contrast_steps@@).</p>',
        "Sperber et al. (2010); Bovens &amp; Hartmann (2003)", label="p_testimony")
    d.content(
        "Pragmatic listener", "All four principles combine in one joint inference",
        '<div class="eq-big">L₁(w, ψ, β, ℓ | u, h) ∝ P(w) P(ψ) P(β) P(ℓ) · S₁<sup>ℓ</sup>(u | b, c, e, ψ, β)</div>'
        '<table class="ledger compact"><tr><th>Quantity</th><th>Read-out</th><th>Measured as</th></tr>'
        '<tr><td><b>Belief in p</b></td><td class="math">P(p)</td><td class="quiet">adoption of the recommendation</td></tr>'
        '<tr><td><b>Inferred goal</b></td><td class="math">E[β]</td><td class="quiet">goal-strength rating</td></tr>'
        '<tr><td><b>Trust</b></td><td class="math">P(ψ = honest)</td><td class="quiet">accountability, detection</td></tr>'
        '<tr><td><b>Perceived consensus</b></td><td class="math">E[c]</td><td class="quiet">consensus messaging</td></tr>'
        '</table>'
        '<p class="under">The listener conditions on the utterance u and on whether they knew p (h). '
        '(i) explains why a marker is chosen, (ii) what it claims, (iii) how the listener checks it, and (iv) what a false '
        'claim reveals about the speaker. (i)–(ii) are standard RSA; (iii)–(iv) are general assumptions, and each is necessary.</p>',
        label="l1")
    d.content(
        "Shared backbone, new mechanisms", "What changes relative to existing common-ground models (@@cg_models@@)",
        '<table class="ledger"><tr><th></th><th>Anderson; Qing et al.; Scontras &amp; Tonhauser</th><th>This model</th></tr>'
        '<tr><td><b>Common ground</b></td><td>inferred or updated distribution over worlds</td><td>listener’s distribution over landscapes</td></tr>'
        '<tr class="ours"><td><b>Claims about CG</b></td><td>none</td><td>truth conditions refer to h, c, e</td></tr>'
        '<tr><td><b>Individual and community</b></td><td>not linked</td><td>self-sampling</td></tr>'
        '<tr><td><b>Unreliable speakers</b></td><td>global learning rate, or none</td><td>credence per claim; inferred speaker type</td></tr>'
        '<tr><td><b>Access</b></td><td>symmetric</td><td>speaker sees c and e, not h</td></tr>'
        '<tr><td><b>Speaker goal</b></td><td>informativity</td><td>informativity + persuasion, inferred by L₁</td></tr>'
        '</table>')
    d.content(
        "Derivation of the contrast", "A listener who did not know p hears each marker",
        '<div class="duo"><div><h3 class="alt">bekanntlich</h3>'
        + spine([("Self-sampling", "I did not know p, so c is probably low"),
                 ("Claim check", "“p is generally known” is probably false"),
                 ("Access", "the speaker knows c, so a false claim suggests deception"),
                 ("Result", "trust drops, and with it belief in p")])
        + '</div><div><h3>ja</h3>'
        + spine([("Claim check", "“you know p” is false: I did not know it"),
                 ("Access", "the speaker cannot see what I know"),
                 ("Attribution", "an honest speaker could have misjudged me"),
                 ("Result", "trust largely intact; belief in p as after a bare assertion")])
        + "</div></div>",
        label="contrast_steps")
    d.content(
        "The persuasion contrast in numbers", "Default parameters; the prediction for knowers is a new test",
        rail("mechanism", "Trust and belief after bare, ja and bekanntlich, by listener knowledge", [
            rail_note("Did not know p", "trust .59 vs. .22", "belief .82 vs. .71: the adoption gap of @@comp_results@@"),
            rail_note("Goal", ".55 vs. .58", "both strengthen L₀’s belief in p, so both signal a goal"),
            rail_note("Knew p", "gap disappears", "belief .89 vs. .90: a prediction not yet tested"),
        ]),
        label="mechanism")
    d.content(
        "Knowledge versus belief claims", "Default parameters; a listener who hears one utterance, and later learns whether p was false",
        '<table class="ledger compact"><tr><th>Utterance</th><th class="cell">Belief in p</th><th class="cell">Perceived consensus</th>'
        '<th class="cell">Trust</th><th class="cell">Trust after p is shown false</th></tr>'
        '<tr><td class="quiet">null (prior)</td><td class="cell">.42</td><td class="cell">.42</td><td class="cell">.91</td><td class="cell">.92</td></tr>'
        '<tr><td><b>bare</b></td><td class="cell">.88</td><td class="cell">.48</td><td class="cell">.84</td><td class="cell">.64</td></tr>'
        '<tr><td><b>ja</b></td><td class="cell">.89</td><td class="cell">.58</td><td class="cell">.80</td><td class="cell">.53</td></tr>'
        '<tr><td><b>bekanntlich</b></td><td class="cell">.88</td><td class="cell">.74</td><td class="cell">.63</td><td class="cell fail">.30</td></tr>'
        '<tr class="ours"><td><b>viele glauben</b></td><td class="cell">.62</td><td class="cell">.65</td><td class="cell">.86</td><td class="cell">.86</td></tr>'
        '</table>'
        + spine([("Accountability (D4, @@vigilance@@)",
                  "knowledge claims stake the speaker’s credibility on p; a belief report survives p’s falsity "
                  "(more trust than after bekanntlich in 99.8% of 400 draws, than after ja in 97%)"),
                 ("Consensus messaging (H7, @@listener_side@@)",
                  "a belief claim moves perceived consensus (+.23) more than belief in p (+.20), because it reaches p only through consensus (83% of draws)")], tight=True),
        label="factive_results")


def part_evaluation(d: Deck) -> None:
    d.section("Evaluation")
    d.content(
        "Evaluation beyond the fitting data", "Development and held-out phenomena, fixed before evaluation",
        '<div class="bands">'
        + band("Why", "a model with free parameters can fit almost any single result; a theory should also predict "
               "phenomena it was not built on")
        + band("Development D1–D4", "may inform modelling decisions: our comprehension result and the three backgrounding "
               "results (@@vigilance@@)", "gold")
        + band("Held out H1–H9, N2", "only tested: the usage facts (@@ja_limits@@, @@strategic@@), consensus messaging, "
               "our production data, and a new prediction", "red")
        + band("Parameter uncertainty", "20 nuisance parameters drawn 400 times; a draw is development-consistent if it "
               "reproduces D1–D4", "opal")
        + band("Criterion", "the share of development-consistent draws in which a held-out sign prediction holds", "green")
        + "</div>",
        label="protocol")
    d.content(
        "Listener-side phenomena", "Each observation becomes a sign prediction on a model quantity",
        '<table class="ledger compact"><tr><th></th><th>Observation</th><th>Model statistic</th></tr>'
        '<tr><td>H9</td><td>soviel ich weiß lowers the inferred goal @@comp_results@@</td><td>L₁ expected goal lowest after soviel ich weiß</td></tr>'
        '<tr><td>H3</td><td>ja’s content is rejected with “How should I know?” @@ja_limits@@</td><td>for a listener who did not know p, ja’s extra claim is doubted more than p</td></tr>'
        '<tr><td>N2</td><td>bekanntlich can be denied directly (new) @@ja_vs_bek@@</td><td>bekanntlich’s consensus claim is doubted more than p</td></tr>'
        '<tr><td>H7</td><td>consensus messages shift perceived consensus more than belief</td><td>after “many believe p”: consensus shift &gt; belief shift &gt; 0</td></tr>'
        '</table>'
        '<p class="under">A listener who rejects an utterance objects to the claim most likely to be false.</p>',
        "van Stekelenburg et al. (2022)", label="listener_side")
    d.content(
        "Speaker-side phenomena", "Felicity as the speaker’s choice probability among alternatives",
        '<table class="ledger compact"><tr><th></th><th>Observation</th><th>Model statistic</th></tr>'
        '<tr><td>H8</td><td>marker choice by goal and controversy @@prod_results@@</td><td>goal effect &gt; 0, controversy effect, smaller goal effect under controversy</td></tr>'
        '<tr><td>H5</td><td>bare assertion of shared p is odd @@ja_limits@@</td><td>bare less likely when the speaker believes the listener knows p</td></tr>'
        '<tr><td>H1</td><td>ja is odd in answers to wh-questions @@ja_limits@@</td><td>ja less likely after the listener has asked</td></tr>'
        '<tr><td>H2</td><td>ja is fine for perceivable p, odd for news @@ja_limits@@</td><td>ja more likely when the listener can perceive p</td></tr>'
        '<tr><td>H4</td><td>ja prefers supporting units @@ja_fits@@</td><td>ja more likely for established (c = .8) than contested (c = .3) p</td></tr>'
        '<tr><td>H6</td><td>manipulative use with shared-knowledge items @@strategic@@</td><td>deceptive minus honest use &gt; 0 for ja, ≤ 0 for soviel ich weiß</td></tr>'
        '</table>',
        label="speaker_side")
    d.content(
        "Held-out results", "Rows: model variants · columns: phenomena · cells: % of development-consistent draws in which the prediction holds",
        figure("heldout", "Share of development-consistent draws in which each held-out phenomenon holds, by variant", size="wide")
        + '<p class="under">The full model predicts 8 of 10. Manipulative use fails (29%); consensus messaging has the right '
        'sign but a belief shift about four times too large.</p>',
        label="heldout")
    d.content(
        "Requirements of the phenomena", "Back to the debate about ja’s condition (@@conditions@@)",
        '<table class="ledger"><tr><th>Reading of ja</th>'
        '<th class="cell">Redundancy H5</th><th class="cell">wh-answers H1</th><th class="cell">Rejection H3</th><th class="cell">Draws</th></tr>'
        '<tr class="ours"><td><b>strong</b> · shared knowledge</td><td class="cell">100</td><td class="cell">100</td><td class="cell">100</td><td class="cell">133</td></tr>'
        '<tr><td><b>weak</b> · uncontroversial</td><td class="cell fail">0</td><td class="cell fail">0</td><td class="cell fail">0</td><td class="cell">118</td></tr>'
        '<tr><td><b>disjunctive</b></td><td class="cell fail">0</td><td class="cell fail">0</td><td class="cell fail">2</td><td class="cell">126</td></tr>'
        '<tr><td><b>lexical uncertainty</b></td><td class="cell">100</td><td class="cell">100</td><td class="cell">98</td><td class="cell">128</td></tr>'
        '</table>'
        + spine([("Why the strong reading wins", "all three phenomena turn on what the listener knows; whenever p is "
                  "established, the weak and disjunctive entries are true whatever the listener knows"),
                 ("Other necessities", "without self-sampling, D2 fails in every draw; without reliability inference, D3 fails")]),
        label="readings_result")
    d.content(
        "Conclusions on the readings of ja", "A condition on the listener’s knowledge is needed; whether a weak reading also exists is open",
        '<table class="ledger compact"><tr><th>Reading</th><th class="cell">H5 · H1 · H3</th><th class="cell">Draws</th>'
        '<th class="cell">N4: ja &gt; bare (new p)</th></tr>'
        '<tr class="ours"><td><b>strong</b></td><td class="cell">100 · 100 · 100</td><td class="cell">133</td><td class="cell">1.5%</td></tr>'
        '<tr><td><b>weak</b></td><td class="cell fail">0 · 0 · 0</td><td class="cell">118</td><td class="cell">76%</td></tr>'
        '<tr><td><b>disjunctive</b></td><td class="cell fail">0 · 0 · 2</td><td class="cell">126</td><td class="cell">75%</td></tr>'
        '<tr><td><b>lexical uncertainty</b></td><td class="cell">100 · 100 · 98</td><td class="cell">128</td><td class="cell">24%</td></tr>'
        '</table>'
        + spine([
            ("Listener knowledge required", "three phenomena from different sources turn on what the listener knows; a "
             "condition that holds whenever p is established cannot produce them"),
            ("Weak reading not excluded", "the strong reading alone predicts as much as lexical uncertainty, but the phenomena "
             "show only that it is necessary, not that a weak reading is absent; N4 separates the two (@@n4@@)"),
            ("Formalisation", "the weak reading is stated as community acceptance; availability of evidence "
             "(Kaufmann &amp; Kaufmann) is not modelled"),
        ], tight=True),
        label="readings_concl")
    d.content(
        "Scope of the variant comparison", "A test of what each set of assumptions can produce, not yet a fit to new data",
        '<div class="duo"><div><h3>What it establishes</h3>'
        '<p><b>In-principle results.</b> A pattern at 0% of all development-consistent draws is out of reach for the '
        'variant, whatever the nuisance parameters; a pattern near 100% does not depend on lucky values.</p>'
        '<p><b>An established method.</b> Mapping which qualitative patterns a model can and cannot produce across its '
        'parameter space answers the objection that a good fit alone is not persuasive.</p></div>'
        '<div><h3 class="alt">What it does not establish</h3>'
        '<p><b>Conditional on the model.</b> Results hold given the other principles, the operationalisations and the '
        'parameter ranges; shares such as 84% vs. 94% are not probabilities.</p>'
        '<p><b>Sign-level, literature data.</b> H1, H3 and H5 are judgements from the literature and share one mechanism; '
        'only the production data (H8) were tested quantitatively.</p></div></div>'
        '<p class="under">Next: experiments with measured data for N4 and N2, and graded judgements for H1 and H5, '
        'so that variants are compared by likelihood rather than by sign.</p>',
        "Roberts &amp; Pashler (2000); Pitt, Kim, Navarro &amp; Myung (2006)", label="method_scope")
    d.content(
        "Literal content versus reasoning", "Ablations replace the pragmatic speaker or listener by a literal one",
        '<table class="ledger compact"><tr><th>Phenomenon (% of 400 draws)</th><th class="cell">Full</th>'
        '<th class="cell">Literal speaker</th><th class="cell">Literal listener</th></tr>'
        '<tr><td>H5, H1, H4, H2 · speaker diagnostics</td><td class="cell">100</td><td class="cell">100</td><td class="cell quiet">=</td></tr>'
        '<tr><td>H3 rejection · N2 denial</td><td class="cell">98 / 100</td><td class="cell">98 / 100</td><td class="cell">90 / 100</td></tr>'
        '<tr class="split"><td>D1 adoption: ja &gt; bekanntlich</td><td class="cell">94</td><td class="cell">100</td><td class="cell fail">57</td></tr>'
        '<tr><td>D1 goal / H9 goal inference</td><td class="cell">78 / 99</td><td class="cell fail">—</td><td class="cell fail">—</td></tr>'
        '<tr><td>D3, D4 reliability phenomena</td><td class="cell">68 / 73</td><td class="cell">30 / 57</td><td class="cell fail">—</td></tr>'
        '<tr><td>H8 production</td><td class="cell">85</td><td class="cell fail">—</td><td class="cell quiet">=</td></tr>'
        '</table>'
        '<p class="under">Upper rows: the diagnostics of use-conditional analyses (@@use_conditional@@) follow from what the '
        'markers claim. Lower rows: persuasion, goal attribution and vigilance (@@vigilance@@) need reasoning about the '
        'speaker. — : no such inference in the ablated model; = : speaker-side, unaffected.</p>',
        label="ablation")
    d.content(
        "From comprehension to production", "Fit to the six comprehension means, then predict 640 production choices",
        '<table class="ledger"><tr><th>Mean marker strength</th><th class="cell">Goal effect, low contr.</th>'
        '<th class="cell">Goal effect, high contr.</th><th class="cell">Consensus effect</th><th class="cell">Attenuation</th></tr>'
        '<tr><td><b>Observed</b></td><td class="cell">+0.27</td><td class="cell">+0.05</td><td class="cell">+0.06</td><td class="cell">+0.22</td></tr>'
        '<tr class="ours"><td><b>Model, fitted to comprehension</b></td><td class="cell">+0.28</td><td class="cell">+0.06</td>'
        '<td class="cell fail">+0.29</td><td class="cell">+0.22</td></tr>'
        '<tr><td><b>Model, default parameters</b></td><td class="cell">+0.18</td><td class="cell">−0.00</td><td class="cell">+0.42</td><td class="cell">+0.18</td></tr>'
        '</table>'
        '<p class="under">The goal × controversy pattern of @@prod_results@@ transfers from listeners to speakers. Base rates '
        'do not (log-likelihood −740 vs. −703 for a uniform baseline): comprehension data do not identify utterance costs.</p>',
        "Cremers, Wilcox &amp; Spector (2023)", label="transfer")
    d.content(
        "A decisive prediction (N4)", "Does ja persuade more than a bare assertion when p is new to the listener?",
        figure("n4", "Distribution of belief after ja minus belief after bare across 400 draws, by reading", size="short")
        + '<p class="under">Strong: “you know p” fails for this listener, so ja ≤ bare. Weak, disjunctive: the consensus '
        'claim adds evidence, so ja &gt; bare. Design: bare vs. ja × listener knew p.</p>',
        label="n4")


def part_conclusion(d: Deck) -> None:
    d.section("Contributions")
    d.content(
        "Advances over previous approaches", "Relative to the approaches of @@use_conditional@@–@@cg_models@@",
        '<table class="ledger compact"><tr><th>Approach</th><th>Open point</th><th>This work</th></tr>'
        '<tr><td><b>Use-conditional semantics</b></td><td>how listeners use the condition</td><td>diagnostics derived from truth conditions over the landscape</td></tr>'
        '<tr><td><b>Analyses of ja</b></td><td>which condition</td><td>a condition on the listener’s knowledge; uncontroversiality and disjunction fail</td></tr>'
        '<tr><td><b>Backgrounding and vigilance</b></td><td>mechanism</td><td>one inference: claims about consensus are evidence, checked by speaker reliability</td></tr>'
        '<tr><td><b>RSA common-ground models</b></td><td>no claims about the CG</td><td>utterances about the CG; self-sampling; access asymmetry</td></tr>'
        '<tr><td><b>LE 2026 model</b></td><td>reactance as a label</td><td>the adoption gap derived; production structure predicted from comprehension</td></tr>'
        '</table>',
        label="contributions")
    d.content(
        "Open issues and next steps", "Limits of the current model and the planned experiment",
        spine([
            ("Production base rates", "utility costs need production norms, or production as training data"),
            ("Two failures", "consensus messaging is too strong; deceptive speakers also overuse soviel ich weiß"),
            ("Two post-hoc decisions", "consensus as common ground in production contexts; weak reading for presupposition triggers"),
            ("Next experiment", "N4 (bare vs. ja × listener knowledge), N2 (denial with “Nein”), and markers that vary "
             "anchor and strength, e.g. ich bin davon überzeugt"),
        ]))
    d.content(
        "Take-home", "Common ground management as a claim about the common ground",
        '<p class="statement">ja claims that <span class="accent">you</span> know p; bekanntlich claims that '
        '<span class="alert">everyone</span> does. A listener can check the second against their own ignorance, and a '
        'speaker can honestly get the first wrong.</p>'
        '<p class="statement-support">The usage facts follow from what each marker claims; persuasion, goal attribution '
        'and vigilance follow from reasoning about the speaker who made the claim.</p>')


REFERENCES = [
    ("Anderson (2021).", "Tell me everything you know: A conversation update system for the RSA framework", "Proceedings of SCiL 4"),
    ("Bergen, Levy &amp; Goodman (2016).", "Pragmatic reasoning through semantic inference", "Semantics &amp; Pragmatics, 9"),
    ("Bovens &amp; Hartmann (2003).", "Bayesian epistemology", "Oxford University Press"),
    ("Clark (2006).", "Context and common ground", "Encyclopedia of Language &amp; Linguistics, Elsevier"),
    ("Clark &amp; Marshall (1981).", "Definite reference and mutual knowledge", "Elements of Discourse Understanding, Cambridge University Press"),
    ("Cremers, Wilcox &amp; Spector (2023).", "Exhaustivity and anti-exhaustivity in the RSA framework", "Cognitive Science, 47"),
    ("Degen (2023).", "The Rational Speech Act framework", "Annual Review of Linguistics, 9"),
    ("Döring (2016).", "Modal particles, discourse structure and common ground management", "PhD thesis, HU Berlin"),
    ("Döring &amp; Repp (2019).", "The modal particles ja and doch and their interaction with discourse structure", "De Gruyter"),
    ("Frank &amp; Goodman (2012).", "Predicting pragmatic reasoning in language games", "Science, 336"),
    ("Galesic, Olsson &amp; Rieskamp (2012).", "Social sampling explains apparent biases in judgments of social environments", "Psychological Science, 23"),
    ("Giunta, Mazzarella &amp; Domaneschi (2025).", "Are presuppositions really misleading?", "Mind &amp; Language, 40"),
    ("Giunta, Roccaforte, Pouscoulous &amp; Lombardi Vallauri (2025).", "Presupposition: Accepted information or embraced beliefs?", "Folia Linguistica, 59"),
    ("Goodman &amp; Stuhlmüller (2013).", "Knowledge and implicature", "Topics in Cognitive Science, 5"),
    ("Gutzmann (2015).", "Use-conditional meaning", "Oxford University Press"),
    ("Karagjosova (2004).", "The meaning and function of German modal particles", "DFKI"),
    ("Kaufmann &amp; Kaufmann (2012).", "Epistemic particles and performativity", "SALT 22"),
    ("Kratzer (1999).", "Beyond “Ouch” and “Oops”", "Handout, Cornell Conference on Context-Dependency"),
    ("Krifka (2008).", "Basic notions of information structure", "Acta Linguistica Hungarica, 55"),
    ("Kroll &amp; Roberts (2019).", "Stating the obvious: Of course as a focus-sensitive marker of uncontroversiality", "Sinn und Bedeutung 23"),
    ("Lewis (1969).", "Convention: A philosophical study", "Harvard University Press"),
    ("Lewis (1979).", "Scorekeeping in a language game", "Journal of Philosophical Logic, 8"),
    ("Lombardi Vallauri (2021).", "Manipulative shallow processing induced by presuppositions and topics", "Frontiers in Communication, 6"),
    ("Mazzarella et al. (2018).", "Saying, presupposing and implicating: How pragmatics modulates commitment", "Journal of Pragmatics, 133"),
    ("Pitt, Kim, Navarro &amp; Myung (2006).", "Global model analysis by parameter space partitioning", "Psychological Review, 113"),
    ("Qing, Goodman &amp; Lassiter (2016).", "A rational speech-act model of projective content", "Proceedings of CogSci 38"),
    ("Repp (2013).", "Common ground management: Modal particles, illocutionary negation and verum", "Beyond Expressives, Brill"),
    ("Roberts &amp; Pashler (2000).", "How persuasive is a good fit? A comment on theory testing", "Psychological Review, 107"),
    ("Sbisà (1999).", "Ideology and the persuasive use of presupposition", "Language and Ideology, Benjamins"),
    ("Scontras &amp; Tonhauser (2025).", "Projection without lexically-specified presupposition: A model for know", "Sinn und Bedeutung 29"),
    ("Seemann &amp; Scheffler (2025).", "German modal particles as discourse signals", "Dialogue &amp; Discourse, 16"),
    ("Sperber et al. (2010).", "Epistemic vigilance", "Mind &amp; Language, 25"),
    ("Stalnaker (2002).", "Common ground", "Linguistics and Philosophy, 25"),
    ("Thoma, Becker &amp; Kißler (2023).", "Presuppositions are more persuasive than assertions if addressees accommodate them", "Applied Psycholinguistics, 44"),
    ("Thurmair (1989).", "Modalpartikeln und ihre Kombinationen", "Niemeyer"),
    ("van Stekelenburg et al. (2022).", "Scientific-consensus communication about contested science", "Psychological Science, 33"),
    ("Viesel (2015).", "Discourse structure and syntactic embedding: The German discourse particle ja", "Amsterdam Colloquium 20"),
    ("Zimmermann (2011).", "Discourse particles", "Semantics: An International Handbook, De Gruyter"),
]


def build() -> str:
    d = Deck()
    d.raw('<section class="slide title">\n'
          '<h1>Saying that something is shared</h1>\n'
          '<p class="kicker">German consensus markers, persuasion and common ground management</p>\n'
          '<p class="author">Hening Wang · Yuhan Guo · Michael Franke</p>\n'
          '<p class="affiliation">University of Tübingen · October 2026</p>\n</section>')
    part_motivation(d)
    part_background(d)
    part_prior_work(d)
    part_experiments(d)
    part_model(d)
    part_evaluation(d)
    part_conclusion(d)
    d.raw('<section class="slide title thank-you">\n<h2>Thank you</h2>\n'
          '<p class="closing-kicker">Questions &amp; discussion</p>\n<div class="closing-rule"></div>\n'
          '<p class="closing-context">Saying that something is shared<br>'
          'Hening Wang · Yuhan Guo · Michael Franke · University of Tübingen</p>\n</section>')
    for page in references_pages(REFERENCES):
        d.raw(page)
    return d.render("Saying that something is shared")


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"wrote {OUT} ({OUT.stat().st_size // 1024} KB)")
