"""Build the October 2026 RSAcm meeting deck (CSP HTML, approved XeliHerb anchor).

Inputs: csp_anchor.css (protected anchor rules), figures/*.png (make_slide_figures.R),
writing/abstract/overview.png and the norming/production plots of the LE 2026 abstract.
Output: rsacm_meeting_2026-10.html (single self-contained file).

Usage (from this directory):  python3 build_deck_v1.py
"""

from __future__ import annotations

from base64 import b64encode
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "rsacm_meeting_2026-10.html"  # v1, kept for provenance; v2 is build_deck.py

IMAGES = {
    "overview": ROOT / "writing" / "abstract" / "overview.png",
    "norming": ROOT / "analysis" / "norming_exp" / "plots" / "norming_topic_means.png",
    "production": ROOT / "analysis" / "production_exp" / "plots" / "fig17c_facet_by_marker.png",
    "comp": HERE / "figures" / "comp_means.png",
    "loto": HERE / "figures" / "contrast_loto.png",
    "mechanism": HERE / "figures" / "mechanism.png",
    "heldout": HERE / "figures" / "heldout.png",
    "n4": HERE / "figures" / "n4.png",
}

TOPIC_CSS = """
/* Topic components (appended after the protected anchor block) */
:root{--serif:"STIX Two Text","Cambria Math",Georgia,serif;--quiet:#6b6875}
.math{font-family:var(--serif);font-weight:400;font-style:normal}
.fig{margin-top:22px;display:flex;justify-content:center;align-items:center}
.fig img{max-width:100%;max-height:468px;display:block}
.fig.wide img{max-height:540px}
.rail{display:grid;grid-template-columns:minmax(0,1fr) 280px;gap:34px;align-items:center;margin-top:24px}
.rail img{max-width:100%;max-height:520px;width:auto;display:block;margin:0 auto}
.rail-notes{border-top:2px solid var(--blue)}
.rail-note{padding:12px 0;border-bottom:1px solid var(--rule);font-size:19px;line-height:1.3;color:var(--quiet)}
.rail-note b{display:block;color:var(--dark);font-size:19px;margin-bottom:3px}
.rail-note .val{font-family:var(--serif);font-size:22px;color:var(--blue)}
.bands{margin-top:30px;border-top:1px solid var(--rule)}
.band{position:relative;display:grid;grid-template-columns:320px minmax(0,1fr);gap:26px;padding:17px 0 17px 22px;border-bottom:1px solid var(--rule);font-size:23px;line-height:1.3}
.band::before{content:"";position:absolute;left:0;top:16px;width:4px;height:28px;background:var(--blue)}
.band.opal::before{background:var(--opal)}
.band.red::before{background:var(--red)}
.band.gold::before{background:var(--gold)}
.band.green::before{background:var(--green)}
.band b{color:var(--dark)}
.band .note{color:var(--quiet)}
.ex{margin:34px 0 0;font-size:25px;line-height:1.4;color:var(--dark)}
.ex .ctx{display:block;margin-bottom:10px;font-size:19px;color:var(--quiet)}
.ex .gloss{display:block;margin-left:44px;color:var(--quiet);font-size:20px;font-style:italic}
.ex-num{display:inline-block;width:44px;color:var(--blue)}
.ex mark{background:none;color:var(--blue);font-weight:900}
.statement{position:relative;max-width:1070px;margin:64px auto 0;padding-top:30px;font-family:var(--serif);font-size:37px;line-height:1.32;color:var(--dark)}
.statement::before{content:"";position:absolute;left:2px;top:0;width:68px;height:5px;background:var(--blue)}
.statement .accent{color:var(--blue)}
.statement .alert{color:var(--red)}
.statement-support{max-width:1070px;margin:34px auto 0;font-size:21px;line-height:1.35;color:var(--quiet)}
.eq-stack{margin-top:26px;border-top:1px solid var(--rule)}
.eq-display{position:relative;padding:20px 20px 18px 200px;border-bottom:1px solid var(--rule);font-family:var(--serif);font-size:29px;line-height:1.3;color:var(--dark)}
.eq-label{position:absolute;left:0;top:22px;width:175px;color:var(--blue);font-family:Lato,"Helvetica Neue",Arial,sans-serif;font-size:13px;font-weight:900;letter-spacing:.12em;text-transform:uppercase}
.eq-note{display:block;margin-top:5px;font-family:Lato,"Helvetica Neue",Arial,sans-serif;font-size:18px;color:var(--quiet)}
table.ledger{width:100%;border-collapse:collapse;margin-top:36px;font-size:22px}
.ledger th{color:var(--blue);font-size:16px;font-weight:900;text-align:left;padding:7px 10px;border-bottom:2px solid var(--blue);letter-spacing:.03em;text-transform:uppercase}
.ledger td{padding:11px 10px;border-bottom:1px solid var(--rule);vertical-align:top;line-height:1.25}
.ledger td.cell{text-align:right;font-family:var(--serif);font-size:24px;white-space:nowrap}
.ledger th.cell{text-align:right}
.ledger tr.split td{border-top:2px solid var(--rule)}
.ledger tr.ours td{background:var(--soft)}
.ledger .fail{color:var(--red)}
.ledger .quiet{color:var(--quiet)}
.ledger.compact td{padding:8px 10px;font-size:20px}
.ledger.compact td.cell{font-size:22px}
.spine{margin-top:30px;counter-reset:spine;border-top:1px solid var(--rule)}
.spine-item{position:relative;padding:16px 0 16px 66px;border-bottom:1px solid var(--rule);font-size:22px;line-height:1.3;color:var(--quiet)}
.spine-item::before{counter-increment:spine;content:counter(spine);position:absolute;left:4px;top:5px;font-family:var(--serif);font-size:36px;color:var(--blue)}
.spine-item b{display:block;color:var(--dark);font-size:24px;margin-bottom:2px}
.under{margin-top:20px;font-size:20px;line-height:1.3;color:var(--quiet)}
"""

NAV_JS = """
<script>
  (()=>{
    const slides=[...document.querySelectorAll(".slide")];
    if("IntersectionObserver" in window&&!window.matchMedia("(prefers-reduced-motion: reduce)").matches){
      slides.forEach(slide=>slide.classList.add("motion-enabled"));
      const observer=new IntersectionObserver(entries=>{
        entries.forEach(entry=>{
          if(!entry.isIntersecting)return;
          entry.target.classList.add("is-active");
          observer.unobserve(entry.target);
        });
      },{threshold:.35});
      slides.forEach(slide=>observer.observe(slide));
    }
    let current=0;
    function go(delta){
      const center=window.scrollY+window.innerHeight/2;
      current=slides.reduce((best,slide,i)=>{
        const d=Math.abs(slide.offsetTop+slide.offsetHeight/2-center);
        const bd=Math.abs(slides[best].offsetTop+slides[best].offsetHeight/2-center);
        return d<bd?i:best;
      },current);
      current=Math.max(0,Math.min(slides.length-1,current+delta));
      slides[current].scrollIntoView({behavior:"smooth",block:"start"});
    }
    window.addEventListener("keydown",event=>{
      if(["ArrowDown","ArrowRight","PageDown"," "].includes(event.key)){event.preventDefault();go(1)}
      if(["ArrowUp","ArrowLeft","PageUp"].includes(event.key)){event.preventDefault();go(-1)}
    });
  })();
</script>
"""


def img(key: str, alt: str) -> str:
    path = IMAGES[key]
    if not path.exists():
        raise FileNotFoundError(f"missing figure {key}: {path}")
    data = b64encode(path.read_bytes()).decode("ascii")
    return f'<img src="data:image/png;base64,{data}" alt="{alt}">'


class Deck:
    def __init__(self) -> None:
        self.slides: list[str] = []
        self.frame = 0

    def content(self, title: str, subtitle: str, body: str, foot: str = "") -> None:
        self.frame += 1
        foot_html = f'<span class="foot">{foot}</span>' if foot else ""
        self.slides.append(
            f'<section class="slide">\n<h2>{title}<span class="subtitle">{subtitle}</span></h2>\n'
            f'{body}\n<span class="num">{self.frame}</span>{foot_html}\n</section>')

    def section(self, title: str) -> None:
        self.slides.append(
            '<section class="slide section-slide">\n'
            '<svg class="section-mark" viewBox="0 0 1280 720" aria-hidden="true">'
            '<line x1="170" y1="0" x2="725" y2="720" stroke="#6082B6" stroke-width="4"></line></svg>\n'
            f'<div class="octagon" aria-hidden="true"></div>\n<h2>{title}</h2>\n</section>')

    def raw(self, html: str) -> None:
        self.slides.append(html)


def band(head: str, note: str, tone: str = "") -> str:
    return f'<div class="band {tone}"><b>{head}</b><span class="note">{note}</span></div>'


def rail_note(head: str, value: str, note: str = "") -> str:
    return f'<div class="rail-note"><b>{head}</b><span class="val">{value}</span>{"<br>" + note if note else ""}</div>'


def build() -> str:
    d = Deck()
    d.raw('<section class="slide title">\n'
          '<h1>Consensus markers and common ground management</h1>\n'
          '<p class="kicker">From the LE 2026 experiments to a probabilistic model</p>\n'
          '<p class="author">Hening Wang · Yuhan Guo · Michael Franke</p>\n'
          '<p class="affiliation">University of Tübingen · October 2026</p>\n</section>')

    # ── Part I: LE 2026 ──
    d.section("Experiments<br>(LE 2026)")
    d.content(
        "A motivating minimal pair", "Same premise, three ways of presenting its status",
        '<p class="ex"><span class="ctx">B wants A to buy an e-bike for hilly Tübingen.</span>'
        '<span class="ex-num">(1)</span>Tübingen ist <mark>ja</mark> hügelig, deshalb solltest du ein E-Bike kaufen.'
        '<span class="gloss">‘Tübingen is, as you know, hilly, so you should buy an e-bike.’</span></p>'
        '<div class="bands">'
        + band("soviel ich weiß · ‘as far as I know’", "restricts p to the speaker’s own epistemic state", "opal")
        + band("ja · ‘as you know’", "presents p as shared between speaker and addressee")
        + band("bekanntlich · ‘as is well known’", "presents p as known in a wider community", "red")
        + "</div>",
        "Thurmair (1989); Karagjosova (2004); Zimmermann (2011)")
    d.content(
        "Three factors behind marker choice", "Utility of presenting p as settled support for a recommendation q",
        '<div class="bands">'
        + band("Propositional controversy", "how disputed p is in general (vaccines vs. zebras), normed per topic", "opal")
        + band("Pragmatic controversy", "how disputed p is in the currently relevant community")
        + band("Speaker goal strength", "how much the speaker wants the addressee to adopt q", "red")
        + "</div>"
        '<div class="eq-stack"><div class="eq-display"><span class="eq-label">LE 2026 utility</span>'
        '<span class="math">U(pc, g) = −w<sub>pc</sub>·pc + w<sub>g</sub>·g − w<sub>int</sub>·pc·g</span>'
        '<span class="eq-note">pc = pc<sub>prop</sub> · pc<sub>prag</sub>; each marker occupies a noisy interval on U</span></div></div>',
        "Wang, Guo &amp; Franke (LE 2026)")
    d.content(
        "Three-step design", "Norming → production (model training) → comprehension",
        f'<div class="fig wide">{img("overview", "Experimental pipeline: cover story, norming, production and comprehension tasks")}</div>')

    d.section("Empirical results")
    d.content(
        "Norming of propositional controversy", "Eight topics with clearly different baseline acceptance",
        f'<div class="rail"><div>{img("norming", "Mean acceptance ratings for the eight topics")}</div>'
        '<div class="rail-notes">'
        + rail_note("Participants", "N = 102", "slider: how widely is p accepted in society?")
        + rail_note("Most disputed", "nutrition, climate")
        + rail_note("Least disputed", "sleep, exercise")
        + rail_note("Use", "pc<sub>prop</sub>", "item baseline for both main experiments")
        + "</div></div>")
    d.content(
        "Production: controversy and goal", "Stronger goals favour stronger markers, less so under high controversy",
        f'<div class="rail"><div>{img("production", "Marker proportions by pragmatic controversy and goal, empirical and model")}</div>'
        '<div class="rail-notes">'
        + rail_note("Design", "N = 80", "2 × 2 within: pc<sub>prag</sub> × goal, 8 topics")
        + rail_note("Goal strength", "+0.28, P(&gt;0) = 1")
        + rail_note("Pragmatic controversy", "−0.17, P(&lt;0) = .98")
        + rail_note("Interaction", "−0.22, P(&lt;0) = .97", "goal effect shrinks under high controversy")
        + "</div></div>",
        "Bayesian regression (LE 2026)")
    d.content(
        "Comprehension: inferred goal and adoption", "ja and bekanntlich signal equal goals, but bekanntlich persuades less",
        f'<div class="rail"><div>{img("comp", "Observed mean goal and adoption ratings by marker and pragmatic controversy")}</div>'
        '<div class="rail-notes">'
        + rail_note("Design", "N = 80", "640 critical trials, 8 topics")
        + rail_note("Goal over soviel ich weiß", "+7 to +13", "for both ja and bekanntlich")
        + rail_note("bekanntlich − ja, goal", "−0.6 [−4.0, 2.7]")
        + rail_note("bekanntlich − ja, adoption", "−5.8 [−10.9, −0.9]")
        + "</div></div>",
        "Categorical beta regression, 95% CrI")
    d.content(
        "Robustness across topics", "Adoption gap in all eight leave-one-topic-out folds; goal difference near zero throughout",
        f'<div class="fig">{img("loto", "bekanntlich minus ja for goal and adoption, full data and each dropped topic")}</div>'
        '<p class="under">The concentration of the gap under low controversy depends on one topic (klimawandel) and is not claimed.</p>')
    d.content(
        "Open questions after LE 2026", "Same intent, different persuasion",
        '<p class="statement">Presenting p as <span class="accent">shared</span> reveals as much persuasive intent as saying it is '
        '<span class="alert">generally known</span>, yet it persuades more. Why?</p>'
        '<div class="bands" style="max-width:1070px;margin-left:auto;margin-right:auto">'
        + band("One latent scale", "the noisy-threshold model orders markers by strength; it cannot say what each marker claims", "gold")
        + band("Inversion adds nothing", "for unseen topics, marker offsets alone predict goal best (RMSE 4.49 vs. 4.87 with RSA term)", "gold")
        + band("Reactance as a label", "the account names the adoption drop; it does not derive it", "gold")
        + "</div>")

    # ── Part II: the model ──
    d.section("A model of common ground management")
    d.content(
        "Epistemic landscapes", "Markers make truth-conditional claims about different parts of the landscape",
        '<div class="eq-stack"><div class="eq-display"><span class="eq-label">State</span>'
        '<span class="math">w = ⟨p, c, h, e⟩</span>'
        '<span class="eq-note">p true? · c share of the community accepting p · h listener knew p · e speaker evidence</span></div></div>'
        '<table class="ledger compact"><tr><th>Utterance</th><th>Truth conditions</th><th>Reading</th></tr>'
        '<tr><td>bare</td><td class="math">p</td><td class="quiet">—</td></tr>'
        '<tr><td>ja, strong</td><td class="math">p ∧ h</td><td class="quiet">the listener knows p</td></tr>'
        '<tr><td>ja, weak</td><td class="math">p ∧ c ≥ θ<sub>w</sub></td><td class="quiet">p is established</td></tr>'
        '<tr><td>ja, disjunctive</td><td class="math">p ∧ (h ∨ c ≥ θ<sub>w</sub>)</td><td class="quiet">known, or verifiable</td></tr>'
        '<tr><td>bekanntlich</td><td class="math">p ∧ c ≥ θ<sub>b</sub></td><td class="quiet">p is generally known</td></tr>'
        '<tr><td>soviel ich weiß</td><td class="math">p ∧ e = weak</td><td class="quiet">limited evidence</td></tr>'
        '<tr><td>presupposition</td><td class="math">p ∧ c ≥ θ<sub>w</sub></td><td class="quiet">auch, wieder</td></tr>'
        '</table>',
        "Bergen et al. (2016); Anderson (2021)")
    d.content(
        "Shared backbone, new mechanisms", "Relation to probabilistic common-ground models",
        '<table class="ledger"><tr><th></th><th>Anderson 2021; Qing et al. 2016; Scontras &amp; Tonhauser 2025</th><th>This model</th></tr>'
        '<tr><td><b>Common ground</b></td><td>inferred or updated distribution over worlds</td><td>listener’s distribution over landscapes</td></tr>'
        '<tr class="ours"><td><b>Claims about CG</b></td><td>utterances update CG, none is about it</td><td>truth conditions refer to h, c, e</td></tr>'
        '<tr><td><b>Individual and community</b></td><td>not linked</td><td>self-sampling: h ~ Bernoulli(c)</td></tr>'
        '<tr><td><b>Fallible testimony</b></td><td>global learning rate, or reliable speaker</td><td>credence per conjunct; honest vs. deceptive speaker</td></tr>'
        '<tr><td><b>Access</b></td><td>symmetric</td><td>speaker observes c and e, not h</td></tr>'
        '<tr><td><b>Speaker goal</b></td><td>informativity (+ QUD)</td><td>informativity + β · persuasion, inferred by L<sub>1</sub></td></tr>'
        '</table>')
    d.content(
        "Four principles", "No component specific to particles or to at-issue content",
        '<div class="eq-stack">'
        '<div class="eq-display"><span class="eq-label">i · Rational choice</span>'
        '<span class="math">U(u) = (1−β) log L<sub>0</sub>(b, c, e | u) + β log L<sub>0</sub>(p | u) − C(u)</span></div>'
        '<div class="eq-display"><span class="eq-label">ii · Meanings</span>'
        '<span class="math">⟦u⟧ ⊆ landscapes</span><span class="eq-note">truth conditions over ⟨p, c, h, e⟩</span></div>'
        '<div class="eq-display"><span class="eq-label">iii · Self-sampling</span>'
        '<span class="math">h ~ Bernoulli(c), &nbsp; P(p | c) = b<sub>0</sub> + (1 − b<sub>0</sub>) c</span></div>'
        '<div class="eq-display"><span class="eq-label">iv · Fallible testimony</span>'
        '<span class="math">L<sub>0</sub>(w | u) ∝ P(w) ∏<sub>φ ∈ u</sub> [ρ<sub>φ</sub> ⟦φ⟧(w) + 1 − ρ<sub>φ</sub>]</span>'
        '<span class="eq-note">L<sub>1</sub> infers landscape, speaker type ψ, goal β and reading of ja</span></div>'
        '</div>',
        "Frank &amp; Goodman (2012); Sperber et al. (2010)")
    d.content(
        "The persuasion contrast", "Default parameters; only a false public claim betrays the speaker",
        f'<div class="rail"><div>{img("mechanism", "Trust and belief after bare, ja and bekanntlich, by listener knowledge")}</div>'
        '<div class="rail-notes">'
        + rail_note("bekanntlich", "c is checkable", "own ignorance → c low → the consensus claim is likely false; the speaker knows c, so falsity signals deception")
        + rail_note("ja", "h is not observable", "the claim ‘you know p’ is false too, but an honest speaker can misjudge the listener")
        + rail_note("Goal", ".55 vs. .58", "both strengthen L<sub>0</sub>’s belief in p")
        + "</div></div>")
    d.content(
        "Evaluation protocol", "Framework and sign criteria fixed before evaluation; code frozen per run",
        '<div class="bands">'
        + band("Development D1–D4", "own comprehension result; Thoma et al. 2023; Giunta et al. 2025; Mazzarella et al. 2018", "gold")
        + band("Held out H1–H9", "wh-answers, rejection, redundancy, supporting units, perceivable p, consensus messaging, manipulative use, production, soviel ich weiß")
        + band("New prediction N2", "bekanntlich deniable with ‘Nein’, ja not", "red")
        + band("Parameter uncertainty", "20 nuisance parameters, 400 draws; development-consistent region = draws reproducing D1–D4", "opal")
        + band("Variants", "lexical uncertainty · strong · weak · disjunctive · no self-sampling · no reliability", "green")
        + "</div>")
    d.content(
        "Held-out phenomena", "Eight of ten hold in at least 84% of the development-consistent region",
        f'<div class="fig wide">{img("heldout", "Share of development-consistent draws in which each held-out phenomenon holds, by variant")}</div>'
        '<p class="under">Failures: manipulative use (29%); consensus messaging has the right sign but a belief shift about four times too large.</p>')
    d.content(
        "Readings of ja", "Three phenomena require a condition on the listener’s knowledge",
        '<table class="ledger"><tr><th>Reading</th><th>Literature</th>'
        '<th class="cell">Redundancy</th><th class="cell">wh-answers</th><th class="cell">Rejection</th><th class="cell">Region</th></tr>'
        '<tr class="ours"><td><b>strong:</b> p ∧ h</td><td>Karagjosova 2004; Repp 2013; Döring 2016</td>'
        '<td class="cell">100</td><td class="cell">100</td><td class="cell">100</td><td class="cell">133</td></tr>'
        '<tr><td><b>weak:</b> p ∧ c ≥ θ</td><td>Kaufmann &amp; Kaufmann 2012</td>'
        '<td class="cell fail">0</td><td class="cell fail">0</td><td class="cell fail">0</td><td class="cell">118</td></tr>'
        '<tr><td><b>disjunctive</b></td><td>Gutzmann 2015; Zimmermann 2011</td>'
        '<td class="cell fail">0</td><td class="cell fail">0</td><td class="cell fail">2</td><td class="cell">126</td></tr>'
        '<tr><td><b>lexical uncertainty</b></td><td>nests weak and strong</td>'
        '<td class="cell">100</td><td class="cell">100</td><td class="cell">98</td><td class="cell">128</td></tr>'
        '</table>'
        '<p class="under">Whenever p is established, the weak and disjunctive entries are true whatever the listener knows. '
        'Presupposition triggers carry the weak reading; self-sampling and reliability inference are each necessary.</p>')
    d.content(
        "Reasoning ablations", "Diagnostics follow from literal content; social inferences need reasoning",
        '<table class="ledger compact"><tr><th>Phenomenon (% of 400 draws)</th><th class="cell">Full</th>'
        '<th class="cell">Literal speaker</th><th class="cell">Literal listener</th></tr>'
        '<tr><td>D1 adoption: ja &gt; bekanntlich</td><td class="cell">94</td><td class="cell">100</td><td class="cell fail">57</td></tr>'
        '<tr><td>D1 goal / H9 goal inference</td><td class="cell">78 / 99</td><td class="cell fail">—</td><td class="cell fail">—</td></tr>'
        '<tr><td>D3, D4 reliability phenomena</td><td class="cell">68 / 73</td><td class="cell">30 / 57</td><td class="cell fail">—</td></tr>'
        '<tr><td>H8 production</td><td class="cell">85</td><td class="cell fail">—</td><td class="cell quiet">=</td></tr>'
        '<tr class="split"><td>H5, H1, H4, H2 speaker diagnostics</td><td class="cell">100</td><td class="cell">100</td><td class="cell quiet">=</td></tr>'
        '<tr><td>H3 rejection · N2 denial</td><td class="cell">98 / 100</td><td class="cell">98 / 100</td><td class="cell">90 / 100</td></tr>'
        '<tr><td>D2 Thoma (presupposition, new content)</td><td class="cell">54</td><td class="cell">4</td><td class="cell">99</td></tr>'
        '</table>'
        '<p class="under">— : the ablated model draws no such inference. = : speaker-side phenomenon, unaffected. '
        'A literal listener shows no ja advantage (median +.003 vs. +.113).</p>')
    d.content(
        "Comprehension → production transfer", "Fit to six comprehension means, then predict 640 production choices",
        '<table class="ledger"><tr><th>Mean marker strength</th><th class="cell">Goal effect, low contr.</th>'
        '<th class="cell">Goal effect, high contr.</th><th class="cell">Consensus effect</th><th class="cell">Attenuation</th></tr>'
        '<tr><td><b>Observed</b></td><td class="cell">+0.27</td><td class="cell">+0.05</td><td class="cell">+0.06</td><td class="cell">+0.22</td></tr>'
        '<tr class="ours"><td><b>Model, fitted to comprehension</b></td><td class="cell">+0.28</td><td class="cell">+0.06</td>'
        '<td class="cell fail">+0.29</td><td class="cell">+0.22</td></tr>'
        '<tr><td><b>Model, default parameters</b></td><td class="cell">+0.18</td><td class="cell">−0.00</td><td class="cell">+0.42</td><td class="cell">+0.18</td></tr>'
        '</table>'
        '<p class="under">The goal × controversy structure transfers; base rates do not '
        '(log-likelihood −740 vs. −703 for a uniform baseline), because utility costs are not identified by comprehension.</p>',
        "Cremers et al. (2023)")
    d.content(
        "A decisive prediction (N4)", "Does ja persuade more than a bare assertion when p is new to the listener?",
        f'<div class="fig">{img("n4", "Distribution of belief after ja minus belief after bare across 400 draws, by reading")}</div>'
        '<p class="under">Planned design: bare vs. ja × listener knew p. Strong reading predicts ja ≤ bare; weak and disjunctive readings predict ja &gt; bare.</p>')
    d.content(
        "Open issues and next steps", "Model limits and the planned experiment",
        '<div class="spine">'
        '<div class="spine-item"><b>Base rates of production</b>utility costs need production norms, or production as training data</div>'
        '<div class="spine-item"><b>Consensus messaging and manipulative use</b>belief shift too large; deceptive speakers also overuse soviel ich weiß</div>'
        '<div class="spine-item"><b>Two post-hoc decisions</b>consensus as common ground in production contexts; weak reading for presupposition triggers</div>'
        '<div class="spine-item"><b>Next experiment</b>N4 (bare vs. ja × listener knowledge), N2 deniability, anchor × strength markers (ich bin überzeugt)</div>'
        '</div>')

    d.raw('<section class="slide title thank-you">\n<h2>Thank you</h2>\n'
          '<p class="closing-kicker">Questions &amp; discussion</p>\n<div class="closing-rule"></div>\n'
          '<p class="closing-context">Consensus markers and common ground management<br>'
          'Hening Wang · Yuhan Guo · Michael Franke · University of Tübingen</p>\n</section>')

    refs = [
        ("Anderson (2021).", "Tell me everything you know: A conversation update system for the RSA framework.", "Proceedings of SCiL 4"),
        ("Bergen, Levy &amp; Goodman (2016).", "Pragmatic reasoning through semantic inference.", "Semantics &amp; Pragmatics, 9"),
        ("Cremers, Wilcox &amp; Spector (2023).", "Exhaustivity and anti-exhaustivity in the RSA framework.", "Cognitive Science, 47"),
        ("Döring (2016).", "Modal particles, discourse structure and common ground management.", "PhD thesis, HU Berlin"),
        ("Frank &amp; Goodman (2012).", "Predicting pragmatic reasoning in language games.", "Science, 336"),
        ("Galesic, Olsson &amp; Rieskamp (2012).", "Social sampling explains apparent biases in judgments of social environments.", "Psychological Science, 23"),
        ("Giunta et al. (2025).", "Presupposition: Accepted information or embraced beliefs?", "Folia Linguistica, 59"),
        ("Gutzmann (2015).", "Use-conditional meaning.", "Oxford University Press"),
        ("Karagjosova (2004).", "The meaning and function of German modal particles.", "DFKI"),
        ("Kaufmann &amp; Kaufmann (2012).", "Epistemic particles and performativity.", "SALT 22"),
        ("Mazzarella et al. (2018).", "Saying, presupposing and implicating: How pragmatics modulates commitment.", "Journal of Pragmatics, 133"),
        ("Qing, Goodman &amp; Lassiter (2016).", "A rational speech-act model of projective content.", "Proceedings of CogSci 38"),
        ("Repp (2013).", "Common ground management: Modal particles, illocutionary negation and verum.", "Beyond Expressives, Brill"),
        ("Scontras &amp; Tonhauser (2025).", "Projection without lexically-specified presupposition: A model for know.", "Sinn und Bedeutung 29"),
        ("Sperber et al. (2010).", "Epistemic vigilance.", "Mind &amp; Language, 25"),
        ("Thoma, Becker &amp; Kißler (2023).", "Presuppositions are more persuasive than assertions if addressees accommodate them.", "Applied Psycholinguistics, 44"),
        ("Thurmair (1989).", "Modalpartikeln und ihre Kombinationen.", "Niemeyer"),
        ("Zimmermann (2011).", "Discourse particles.", "Semantics: An International Handbook, De Gruyter"),
    ]
    entries = [f'<div class="reference-entry"><b>{a}</b> “{t}” <em>{v}</em>.</div>' for a, t, v in refs]
    for page, chunk in enumerate((entries[:10], entries[10:]), start=1):
        half = (len(chunk) + 1) // 2
        d.raw(f'<section class="slide reference-slide">\n<span class="appendix-label">Appendix · References {page}/2</span>\n'
              '<h2>References</h2>\n<div class="reference-grid">'
              f'<div class="reference-list">{"".join(chunk[:half])}</div>'
              f'<div class="reference-list">{"".join(chunk[half:])}</div></div>\n</section>')

    anchor_css = (HERE / "csp_anchor.css").read_text()
    return ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<meta name="author" content="Hening Wang">\n'
            '<title>Consensus markers and common ground management</title>\n<link rel="icon" href="data:,">\n'
            f'<style>\n{anchor_css}\n{TOPIC_CSS}\n</style>\n</head>\n<body><main class="deck">\n'
            + "\n".join(d.slides) + "\n</main>\n" + NAV_JS + "</body>\n</html>\n")


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"wrote {OUT} ({OUT.stat().st_size // 1024} KB)")
