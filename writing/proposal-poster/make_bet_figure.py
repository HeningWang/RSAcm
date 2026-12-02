"""Illustrative figure for the poster: probability of choosing ja over the bare sentence
as a function of the speaker's estimate that the listener will object (delta_S).
Parameters are illustrative, not fitted: k=1 (gain from one open proposal fewer),
a=1 (cost of presenting established content as open), c=2.5 (stake), lam=2 (softmax)."""
import math

K, A, C, LAM = 1.0, 1.0, 2.5, 2.0
W, H = 1100, 640
X0, X1, Y0, Y1 = 150, 1060, 560, 70  # plot box: x left/right, y bottom/top


def p_ja(delta, established):
    diff = K + (A if established else 0.0) - C * delta
    return 1.0 / (1.0 + math.exp(-LAM * diff))


def sx(d):
    return X0 + d * (X1 - X0)


def sy(p):
    return Y0 - p * (Y0 - Y1)


def path(established):
    pts = [(sx(i / 100), sy(p_ja(i / 100, established))) for i in range(101)]
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)


POINTS = [  # (label, delta, established, colour, dx, dy, anchor)
    ("(1)", 0.0, True, "#102064", 18, -14, "start"),
    ("(2)", 0.15, False, "#102064", 16, -18, "start"),
    ("(3a)", 0.5, False, "#102064", 16, -18, "start"),
    ("(3b)", 1.0, False, "#8B0000", -18, -18, "end"),
]


def main():
    out = [f'<svg class="betfig" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" '
           'font-family="Helvetica Neue, Helvetica, Arial, sans-serif" font-size="36">']
    out.append(f'<line x1="{X0}" y1="{Y0}" x2="{X1}" y2="{Y0}" stroke="#1F2328" stroke-width="2.5"/>')
    out.append(f'<line x1="{X0}" y1="{Y0}" x2="{X0}" y2="{Y1}" stroke="#1F2328" stroke-width="2.5"/>')
    yh = sy(0.5)
    out.append(f'<line x1="{X0}" y1="{yh:.1f}" x2="{X1}" y2="{yh:.1f}" stroke="#B1B3B3" stroke-width="2" stroke-dasharray="8 6"/>')
    for p in (0, 0.5, 1):
        out.append(f'<text x="{X0-14}" y="{sy(p)+10:.1f}" text-anchor="end" font-size="34">{p:g}</text>')
    for d in (0, 0.5, 1):
        out.append(f'<text x="{sx(d):.1f}" y="{Y0+38}" text-anchor="middle" font-size="34">{d:g}</text>')
    out.append(f'<text x="{(X0+X1)/2:.0f}" y="{Y0+76}" text-anchor="middle">speaker\'s estimate that the listener will object</text>')
    out.append(f'<text transform="translate(52,{(Y0+Y1)/2:.0f}) rotate(-90)" text-anchor="middle">P(<tspan font-style="italic">ja</tspan> rather than bare)</text>')
    out.append(f'<path d="{path(True)}" fill="none" stroke="#102064" stroke-width="5" stroke-dasharray="14 9"/>')
    out.append(f'<path d="{path(False)}" fill="none" stroke="#102064" stroke-width="5"/>')
    out.append(f'<text x="{sx(0.62):.0f}" y="{sy(p_ja(0.62, True))-22:.0f}" font-size="34" fill="#102064">p already established</text>')
    out.append(f'<text x="{sx(0.22):.0f}" y="{sy(p_ja(0.22, False))+60:.0f}" font-size="34" fill="#102064">p new</text>')
    for lab, d, est, col, dx, dy, anc in POINTS:
        x, y = sx(d), sy(p_ja(d, est))
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="{col}"/>')
        out.append(f'<text x="{x+dx:.1f}" y="{y+dy:.1f}" text-anchor="{anc}" font-weight="700" fill="{col}">{lab}</text>')
    out.append('</svg>')
    print("\n".join(out))


if __name__ == "__main__":
    main()
