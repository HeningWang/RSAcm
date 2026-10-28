"""Shared CSS, navigation and slide helpers for the RSAcm meeting decks.

The protected CSP anchor rules live in csp_anchor.css; TOPIC_CSS is appended after them.
"""

from __future__ import annotations

import re
from base64 import b64encode
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

TOPIC_CSS = """
/* Topic components (appended after the protected anchor block) */
:root{--serif:"STIX Two Text","Cambria Math",Georgia,serif;--quiet:#6b6875}
.math{font-family:var(--serif);font-weight:400;font-style:normal}
.fig{margin-top:22px;display:flex;justify-content:center;align-items:center}
.fig img{max-width:100%;max-height:468px;display:block}
.fig.wide img{max-height:520px}
.fig.short img{max-height:430px}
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
.exl{margin-top:24px;border-top:1px solid var(--rule)}
.exr{display:grid;grid-template-columns:56px minmax(0,1fr) 150px;gap:14px;padding:12px 0;border-bottom:1px solid var(--rule);align-items:start}
.exr .n{color:var(--blue);font-size:22px;padding-top:2px}
.exr .s{font-size:23px;color:var(--dark);line-height:1.32}
.exr .c{display:block;font-size:17px;color:var(--quiet);margin-bottom:3px}
.exr .g{display:block;font-size:18px;color:var(--quiet);font-style:italic;margin-top:3px}
.exr .lab{font-size:15px;font-weight:900;color:var(--blue);letter-spacing:.05em;text-transform:uppercase;text-align:right;padding-top:5px}
.exr mark{background:none;color:var(--blue);font-weight:900}
.jdg{color:var(--red);font-weight:900;margin-right:1px}
.ref{display:inline-block;margin-left:6px;padding:0 6px;border:1px solid var(--blue);border-radius:2px;color:var(--blue);font-size:13px;font-weight:900;letter-spacing:.03em;vertical-align:2px}
.trial{max-width:1040px;margin:30px auto 0;padding:24px 32px;border-left:4px solid var(--blue);background:#f7f8fb;font-size:22px;line-height:1.42;color:var(--dark)}
.trial .ctx{display:block;color:var(--text);font-size:20px;margin-bottom:12px}
.trial .q{display:block;margin-top:12px;color:var(--blue);font-size:19px}
.duo{display:grid;grid-template-columns:1fr 1fr;gap:44px;margin-top:30px}
.duo h3{margin:0 0 10px;padding-bottom:8px;border-bottom:2px solid var(--blue);font-size:24px;color:var(--dark)}
.duo h3.alt{border-bottom-color:var(--red)}
.duo p{margin:0 0 10px;font-size:20px;line-height:1.35}
.duo .spine{margin-top:6px}
.duo .spine-item{font-size:19px;padding:10px 0 10px 50px}
.duo .spine-item::before{font-size:28px;top:4px}
.duo .spine-item b{font-size:20px}
.verdict{display:grid;grid-template-columns:1fr 1fr;gap:44px;margin-top:22px}
.verdict div{padding-top:10px;font-size:20px;line-height:1.35;color:var(--quiet)}
.verdict b{display:block;margin-bottom:5px;font-size:15px;font-weight:900;letter-spacing:.06em;text-transform:uppercase}
.verdict .good{border-top:3px solid var(--green)}
.verdict .good b{color:var(--green)}
.verdict .gap{border-top:3px solid var(--red)}
.verdict .gap b{color:var(--red)}
.bands.tight .band{font-size:20px;padding:11px 0 11px 22px;grid-template-columns:300px minmax(0,1fr)}
.bands.tight .band::before{top:12px;height:24px}
.statement.tight{margin-top:36px}
.spine.tight{margin-top:18px}
.spine.tight .spine-item{padding:9px 0 9px 56px;font-size:19px}
.spine.tight .spine-item::before{font-size:28px;top:3px}
.spine.tight .spine-item b{font-size:20px}
.ledger.compact{margin-top:24px}
.eq-big{margin:30px 0 0;padding:22px 0;border-top:1px solid var(--rule);border-bottom:1px solid var(--rule);text-align:center;font-family:var(--serif);font-size:32px;color:var(--dark)}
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


def img(path: Path, alt: str) -> str:
    if not path.exists():
        raise FileNotFoundError(f"missing figure: {path}")
    data = b64encode(path.read_bytes()).decode("ascii")
    return f'<img src="data:image/png;base64,{data}" alt="{alt}">'


def band(head: str, note: str, tone: str = "") -> str:
    return f'<div class="band {tone}"><b>{head}</b><span class="note">{note}</span></div>'


def rail_note(head: str, value: str, note: str = "") -> str:
    extra = "<br>" + note if note else ""
    return f'<div class="rail-note"><b>{head}</b><span class="val">{value}</span>{extra}</div>'


class Deck:
    """Collects slides, numbers narrative frames and resolves @@label@@ cross-references."""

    def __init__(self) -> None:
        self.slides: list[str] = []
        self.frame = 0
        self.labels: dict[str, int] = {}

    def content(self, title: str, subtitle: str, body: str, foot: str = "", label: str = "") -> None:
        self.frame += 1
        if label:
            self.labels[label] = self.frame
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

    def render(self, title: str) -> str:
        body = "\n".join(self.slides)

        def resolve(match: re.Match[str]) -> str:
            key = match.group(1)
            if key not in self.labels:
                raise KeyError(f"unknown slide label: {key}")
            return f'<span class="ref">slide {self.labels[key]}</span>'

        def resolve_range(match: re.Match[str]) -> str:
            first, last = (self.labels[k] for k in match.groups())
            return f'<span class="ref">slides {first}–{last}</span>'

        body = re.sub(r"@@([a-z0-9_]+)@@–@@([a-z0-9_]+)@@", resolve_range, body)
        body = re.sub(r"@@([a-z0-9_]+)@@", resolve, body)
        anchor_css = (HERE / "csp_anchor.css").read_text(encoding="utf-8")
        return ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
                '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
                '<meta name="author" content="Hening Wang">\n'
                f'<title>{title}</title>\n<link rel="icon" href="data:,">\n'
                f'<style>\n{anchor_css}\n{TOPIC_CSS}\n</style>\n</head>\n<body><main class="deck">\n'
                + body + "\n</main>\n" + NAV_JS + "</body>\n</html>\n")


def references_pages(entries: list[tuple[str, str, str]], per_page: int = 12) -> list[str]:
    html = [f'<div class="reference-entry"><b>{a}</b> “{t}” <em>{v}</em>.</div>' for a, t, v in entries]
    pages = [html[i:i + per_page] for i in range(0, len(html), per_page)]
    out = []
    for k, chunk in enumerate(pages, start=1):
        half = (len(chunk) + 1) // 2
        out.append(f'<section class="slide reference-slide">\n<span class="appendix-label">Appendix · References {k}/{len(pages)}</span>\n'
                   '<h2>References</h2>\n<div class="reference-grid">'
                   f'<div class="reference-list">{"".join(chunk[:half])}</div>'
                   f'<div class="reference-list">{"".join(chunk[half:])}</div></div>\n</section>')
    return out
