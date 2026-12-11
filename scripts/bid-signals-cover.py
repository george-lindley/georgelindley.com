# Generates the cover (card) and banner for the Business Intelligence from Public Tenders project:
#   python3 scripts/bid-signals-cover.py <outdir>, then screenshot card.html / banner.html with headless Chrome.
# Four signals for one illustrative tender, each with the signal strength the 2025 test found.
import sys

FONTS = "/Users/george/Desktop/programming/projects/georgelindley.com/dist/_astro/fonts"
# A dark navy scheme with gold, sky and coral, so it reads apart from the orange/teal two-tower cover.
INK, MUTED, RULE, PANEL = "#f4f1ea", "#93a0ba", "#2e3a52", "#1b2437"
OR, TE, RED, GREY = "#f5b83d", "#4fb3e8", "#ff6f6f", "#5b6780"


def bars(x, y, n, col):
    """Signal strength: three bars of rising height, n of them lit."""
    return "".join(f'<rect x="{x+i*16}" y="{y-10-i*9}" width="10" height="{10+i*9}" rx="2" fill="{col if i < n else RULE}"/>' for i in range(3))


def panel(x, y, w, h, label, strength, col, value, note, body):
    # strength None: described from history, not one of the tested predictions.
    word = "From past awards" if strength is None else ["No signal", "Some signal", "Good signal", "Strong signal"][strength]
    badge = "" if strength is None else bars(w - 84, 52, strength, col)
    lit = strength != 0
    return (f'<g transform="translate({x},{y})">'
            f'<rect width="{w}" height="{h}" rx="18" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
            f'<rect width="8" height="{h-36}" y="18" rx="4" fill="{col}"/>'
            f'<text x="36" y="52" font-size="20" font-weight="600" letter-spacing="2.5" fill="{MUTED}">{label}</text>'
            f'{badge}'
            f'<text x="{w - (100 if strength is not None else 36)}" y="52" text-anchor="end" font-size="17" font-weight="500" fill="{col if lit else MUTED}">{word}</text>'
            f'<text x="36" y="112" font-size="44" font-weight="600" fill="{INK if lit else GREY}">{value}</text>'
            f'{body(36, 140, w - 72)}'
            f'<text x="36" y="{h-22}" font-size="19" fill="{MUTED}">{note}</text></g>')


def price_body(x, y, w):
    # A log-scale track from SAR 0.1m to 20m, with the predicted band (half to double) on it.
    import math
    pos = lambda v: x + w * (math.log10(v) - math.log10(0.1)) / (math.log10(20) - math.log10(0.1))
    a, b, m = pos(0.6), pos(2.4), pos(1.2)
    ticks = "".join(f'<text x="{pos(v)}" y="{y+56}" text-anchor="middle" font-size="14" fill="{MUTED}">{t}</text>'
                    for v, t in [(0.1, "0.1m"), (1, "1m"), (10, "10m")])
    return (f'<rect x="{x}" y="{y+18}" width="{w}" height="12" rx="6" fill="{RULE}"/>'
            f'<rect x="{a}" y="{y+12}" width="{b-a}" height="24" rx="12" fill="{OR}" fill-opacity="0.85"/>'
            f'<circle cx="{m}" cy="{y+24}" r="9" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>{ticks}')


def rivals_body(x, y, w):
    dots = []
    for i in range(9):
        lit = i < 4 or i < 6 and "partial"
        op = 1 if i < 4 else (0.35 if i < 6 else 0)
        stroke = TE if i < 6 else RULE
        dots.append(f'<circle cx="{x+18+i*42}" cy="{y+26}" r="15" fill="{TE}" fill-opacity="{op}" stroke="{stroke}" stroke-width="3"/>')
    return "".join(dots)


def reject_body(x, y, w):
    cells = []
    for i in range(12):
        col = RED if i % 3 == 0 else "#4a2b3a"
        cells.append(f'<rect x="{x+i*(w/12)}" y="{y+10}" width="{w/12-8}" height="32" rx="6" fill="{col}"/>')
    return "".join(cells)


def gap_body(x, y, w):
    return (f'<rect x="{x}" y="{y+18}" width="{w}" height="12" rx="6" fill="{RULE}"/>'
            f'<rect x="{x+w*0.08}" y="{y+12}" width="{w*0.84}" height="24" rx="12" fill="none" stroke="{GREY}" stroke-width="2.5" stroke-dasharray="7 6"/>')


PANELS = [
    ("PRICE TO BEAT", 3, OR, "SAR 0.6–2.4m", "A check on scale, not a price to bid", price_body),
    ("COMPLIANT RIVALS", 1, TE, "4–6", "Category and agency matter most", rivals_body),
    ("REJECTION RISK", None, RED, "1 in 3", "Bids rejected on similar tenders", reject_body),
    ("MARGIN TO 2ND", 0, GREY, "~15%", "No better than the typical gap", gap_body),
]


def header(x, y, w):
    return (f'<text x="{x}" y="{y}" font-size="22" font-weight="600" letter-spacing="3" fill="{OR}">✦ BEFORE YOU BID</text>'
            f'<text x="{x}" y="{y+44}" font-size="32" font-weight="600" fill="{INK}">English courseware, preparatory year</text>'
            f'<text x="{x+w}" y="{y+44}" text-anchor="end" font-size="20" fill="{MUTED}">Illustrative tender · public university</text>')


def page(w, h, body):
    faces = "".join(f'@font-face{{font-family:P;src:url("file://{FONTS}/{f}") format("woff2");font-weight:{wt};}}'
                    for f, wt in [("5fd18dd3e8b9ea31.woff2", 400), ("0599676d03ac86db.woff2", 500), ("5f6be5370034c958.woff2", 600)])
    bg = "background:radial-gradient(circle,#223049 1.6px,transparent 2px) 0 0/26px 26px,#111a2b;"
    return (f'<html><head><style>{faces}html,body{{margin:0}}body{{width:{w}px;height:{h}px;{bg}font-family:P}}</style></head>'
            f'<body><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="P">{body}</svg></body></html>')


out = sys.argv[1]
# Card: header plus a 2x2 grid.
W, H, M, G = 1240, 700, 40, 24
pw, ph = (W - 2 * M - G) / 2, 250
card = header(M, 62, W - 2 * M) + "".join(
    panel(M + (i % 2) * (pw + G), 150 + (i // 2) * (ph + G), pw, ph, *p) for i, p in enumerate(PANELS))
open(f"{out}/card.html", "w").write(page(W, H, card))
# Banner: header plus four panels in a row, drawn at 2133x600 and scaled 1.5x to fill 3200x900.
W, M, G = 2133, 60, 20
pw = (W - 2 * M - 3 * G) / 4
row = header(M, 150, W - 2 * M) + "".join(panel(M + i * (pw + G), 230, pw, 260, *p) for i, p in enumerate(PANELS))
open(f"{out}/banner.html", "w").write(page(3200, 900, f'<g transform="scale(1.5)">{row}</g>'))
