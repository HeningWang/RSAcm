"""Prototype predictions for the poster: P(ja rather than bare) for four listener states
under three variants of the model. Parameters are illustrative, not fitted.

Objection probability estimated by the speaker:
  mentalist  delta = 1 - b_hat                 (beliefs only)
  normative  delta = 1 if L said not-p else 0  (public record only)
  both       delta = 1 if L said not-p else 1 - b_hat
Choice: P(ja) = logistic(LAM * (K - C * delta)), p new (not settled)."""
import math

K, C, LAM = 1.0, 2.5, 2.0
STATES = [  # label lines, speaker's estimate of L's belief in p, L said not-p
    (("believes p,", "said nothing"), 0.9, False),
    (("doubts p,", "said nothing"), 0.3, False),
    (("said not-p,", "now believes p"), 0.9, True),
    (("said not-p,", "believes not-p"), 0.1, True),
]
VIEWS = [("mentalist", "#B1B3B3"), ("normative", "#7A86B8"), ("both (the bet)", "#8B0000")]


def delta(view, b_hat, said_not_p):
    if view == "mentalist":
        return 1 - b_hat
    if view == "normative":
        return 1.0 if said_not_p else 0.0
    return 1.0 if said_not_p else 1 - b_hat


def p_ja(d):
    return 1 / (1 + math.exp(-LAM * (K - C * d)))


def main():
    W, H = 1300, 640
    X0, X1, Y0, Y1 = 120, 1280, 500, 60
    gw = (X1 - X0) / len(STATES)
    bw = gw * 0.22
    out = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" font-family="Helvetica Neue, Helvetica, Arial, sans-serif" font-size="32">']
    out.append(f'<line x1="{X0}" y1="{Y0}" x2="{X1}" y2="{Y0}" stroke="#1F2328" stroke-width="2.5"/>')
    for p in (0, 0.5, 1):
        y = Y0 - p * (Y0 - Y1)
        out.append(f'<line x1="{X0}" y1="{y:.0f}" x2="{X1}" y2="{y:.0f}" stroke="#E0E2E6" stroke-width="2"/>')
        out.append(f'<text x="{X0-14}" y="{y+11:.0f}" text-anchor="end" font-size="30">{p:g}</text>')
    out.append(f'<text transform="translate(40,{(Y0+Y1)/2:.0f}) rotate(-90)" text-anchor="middle" font-size="30">P(<tspan font-style="italic">ja</tspan>)</text>')
    for gi, (lab, b_hat, said) in enumerate(STATES):
        gx = X0 + gi * gw + gw / 2
        if gi in (1, 2):
            out.append(f'<rect x="{X0 + gi*gw + 6:.0f}" y="{Y1-20}" width="{gw-12:.0f}" height="{Y0-Y1+20}" fill="#102064" opacity="0.06"/>')
        for vi, (vname, col) in enumerate(VIEWS):
            v = p_ja(delta(vname.split()[0], b_hat, said))
            x = gx + (vi - 1) * (bw + 8) - bw / 2
            y = Y0 - v * (Y0 - Y1)
            out.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{bw:.0f}" height="{Y0-y:.0f}" fill="{col}"/>')
        out.append(f'<text x="{gx:.0f}" y="{Y0+44}" text-anchor="middle" font-size="29">{lab[0]}</text>')
        out.append(f'<text x="{gx:.0f}" y="{Y0+80}" text-anchor="middle" font-size="29">{lab[1]}</text>')
    lx = X0 + 20
    for vname, col in VIEWS:
        out.append(f'<rect x="{lx}" y="{H-36}" width="30" height="30" fill="{col}"/>')
        out.append(f'<text x="{lx+42}" y="{H-11}" font-size="29">{vname}</text>')
        lx += 360
    out.append('</svg>')
    print("\n".join(out))
    for lab, b_hat, said in STATES:
        print(" ".join(lab), [round(p_ja(delta(v.split()[0], b_hat, said)), 2) for v, _ in VIEWS], file=__import__("sys").stderr)


if __name__ == "__main__":
    main()
