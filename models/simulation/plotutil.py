import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")
os.makedirs(OUT, exist_ok=True)


def svg(fname, title, series, w=720, h=300, xlabel="time (ms)", xs=1e3):
    allx = [x * xs for s in series for x in s[1]]
    ally = [y for s in series for y in s[2]]
    x0, x1, y0, y1 = min(allx), max(allx), min(ally), max(ally)
    if y1 - y0 < 1e-9:
        y1 = y0 + 1
    pad = 40

    def X(x):
        return pad + (x - x0) / (x1 - x0) * (w - 2 * pad)

    def Y(y):
        return h - pad - (y - y0) / (y1 - y0) * (h - 2 * pad)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><rect width="100%" height="100%" fill="white"/>',
         f'<text x="{pad}" y="16" font-family="Helvetica" font-size="13" font-weight="bold">{title}</text>',
         f'<line x1="{pad}" y1="{h - pad}" x2="{w - pad}" y2="{h - pad}" stroke="#888"/><line x1="{pad}" y1="{pad}" x2="{pad}" y2="{h - pad}" stroke="#888"/>',
         f'<text x="{pad}" y="{h - pad + 14}" font-size="10" font-family="Helvetica">{x0:.4g}</text><text x="{w - pad - 30}" y="{h - pad + 14}" font-size="10" font-family="Helvetica">{x1:.4g} {xlabel}</text>',
         f'<text x="2" y="{h - pad}" font-size="10" font-family="Helvetica">{y0:.3g}</text><text x="2" y="{pad + 4}" font-size="10" font-family="Helvetica">{y1:.3g}</text>']
    cols = ["#1f77b4", "#d62728", "#2ca02c", "#9467bd", "#ff7f0e"]
    for k, (name, xv, yv) in enumerate(series):
        step = max(1, len(xv) // 900)
        pts = " ".join(f"{X(a * xs):.1f},{Y(b):.1f}" for a, b in list(zip(xv, yv))[::step])
        o.append(f'<polyline fill="none" stroke="{cols[k % 5]}" stroke-width="1.3" points="{pts}"/>')
        o.append(f'<text x="{w - pad - 150}" y="{24 + 13 * k}" font-size="11" fill="{cols[k % 5]}" font-family="Helvetica">{name}</text>')
    o.append("</svg>")
    open(os.path.join(OUT, fname), "w").write("\n".join(o))
