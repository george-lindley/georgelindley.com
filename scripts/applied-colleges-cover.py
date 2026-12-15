# Generates the cover (card) and banner for the Applied Colleges employability pathway project:
#   python3 scripts/applied-colleges-cover.py <outdir>, then screenshot card.html / banner.html with headless Chrome.
# The two-year pathway: a year of English, then a diploma subject with an industry certificate, ending in two awards.
import sys

FONTS = "/Users/george/Desktop/programming/projects/georgelindley.com/dist/_astro/fonts"
# A light scheme in deep green and sand, so it reads apart from the orange/teal and indigo/violet tender covers.
INK, MUTED, RULE, PANEL = "#1f2a24", "#7f8a82", "#e3e6dc", "#ffffff"
GREEN, SAND, SAND_LT, GREEN_LT = "#1f7a5a", "#c08a2e", "#f6ecd8", "#dcefe6"

TRACKS = ["IT Specialist", "Microsoft Office", "Generative AI", "Data Analytics"]


def chip(x, y, label, w):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="46" rx="23" fill="{SAND_LT}" stroke="{SAND}" stroke-width="2"/>'
            f'<text x="{x + w/2}" y="{y + 30}" text-anchor="middle" font-size="19" font-weight="500" fill="{INK}">{label}</text>')


def year(x, y, w, h, label, col, title, note, body):
    return (f'<g transform="translate({x},{y})">'
            f'<rect width="{w}" height="{h}" rx="18" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
            f'<rect width="{w}" height="8" rx="4" fill="{col}"/>'
            f'<text x="32" y="56" font-size="20" font-weight="600" letter-spacing="2.5" fill="{col}">{label}</text>'
            f'<text x="32" y="104" font-size="36" font-weight="600" fill="{INK}">{title}</text>'
            f'{body(32, 130, w - 64)}'
            f'<text x="32" y="{h - 26}" font-size="18" fill="{MUTED}">{note}</text></g>')


def english_body(x, y, w):
    # Rising CEFR steps up to the B1+ target, the last one lit.
    steps = ["A1", "A2", "B1", "B1+"]
    sw = (w - 3 * 10) / 4
    out = []
    for i, s in enumerate(steps):
        hgt = 30 + i * 16
        lit = i == 3
        out.append(f'<rect x="{x + i*(sw+10)}" y="{y + 84 - hgt}" width="{sw}" height="{hgt}" rx="6" '
                   f'fill="{GREEN if lit else GREEN_LT}"/>'
                   f'<text x="{x + i*(sw+10) + sw/2}" y="{y + 110}" text-anchor="middle" font-size="16" '
                   f'font-weight="{600 if lit else 400}" fill="{GREEN if lit else MUTED}">{s}</text>')
    return "".join(out)


def tracks_body(x, y, w):
    cw = (w - 12) / 2
    return "".join(chip(x + (i % 2) * (cw + 12), y + (i // 2) * 56, t, cw) for i, t in enumerate(TRACKS))


def arrow(x, y):
    return (f'<line x1="{x}" y1="{y}" x2="{x + 34}" y2="{y}" stroke="{MUTED}" stroke-width="3"/>'
            f'<path d="M{x + 30},{y - 9} L{x + 42},{y} L{x + 30},{y + 9}" fill="none" stroke="{MUTED}" stroke-width="3"/>')


def awards(x, y, w):
    half = (w - 60) / 2
    def badge(bx, col, fill, label, sub):
        return (f'<rect x="{bx}" y="{y}" width="{half}" height="70" rx="14" fill="{fill}" stroke="{col}" stroke-width="2"/>'
                f'<circle cx="{bx + 38}" cy="{y + 35}" r="14" fill="{col}"/>'
                f'<path d="M{bx + 31},{y + 35} l5,6 l10,-12" fill="none" stroke="#fff" stroke-width="3"/>'
                f'<text x="{bx + 66}" y="{y + 32}" font-size="21" font-weight="600" fill="{INK}">{label}</text>'
                f'<text x="{bx + 66}" y="{y + 56}" font-size="16" fill="{MUTED}">{sub}</text>')
    return (badge(x, GREEN, GREEN_LT, "Applied College diploma", "Awarded by the university")
            + f'<text x="{x + half + 30}" y="{y + 46}" text-anchor="middle" font-size="32" font-weight="600" fill="{MUTED}">+</text>'
            + badge(x + half + 60, SAND, SAND_LT, "International certificate", "Certiport, recognised by employers"))


def header(x, y, w):
    return (f'<text x="{x}" y="{y}" font-size="22" font-weight="600" letter-spacing="3" fill="{GREEN}">✦ TWO-YEAR PATHWAY</text>'
            f'<text x="{x}" y="{y + 44}" font-size="32" font-weight="600" fill="{INK}">From college to the workplace, in two years</text>'
            f'<text x="{x + w}" y="{y + 44}" text-anchor="end" font-size="20" fill="{MUTED}">Tailored with four Applied Colleges</text>')


def page(w, h, body):
    faces = "".join(f'@font-face{{font-family:P;src:url("file://{FONTS}/{f}") format("woff2");font-weight:{wt};}}'
                    for f, wt in [("5fd18dd3e8b9ea31.woff2", 400), ("0599676d03ac86db.woff2", 500), ("5f6be5370034c958.woff2", 600)])
    bg = "background:radial-gradient(circle,#dfe3d6 1.6px,transparent 2px) 0 0/26px 26px,#f6f6ef;"
    return (f'<html><head><style>{faces}html,body{{margin:0}}body{{width:{w}px;height:{h}px;{bg}font-family:P}}</style></head>'
            f'<body><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="P">{body}</svg></body></html>')


def layout(x, y, w):
    """Header, the two years side by side with an arrow between, and the two awards below."""
    gap = 56
    pw = (w - gap) / 2
    return (header(x, y, w)
            + year(x, y + 88, pw, 300, "YEAR 1", GREEN, "Intensive English", "Flipped learning, inside Blackboard", english_body)
            + arrow(x + pw + 7, y + 88 + 150)
            + year(x + pw + gap, y + 88, pw, 300, "YEAR 2", SAND, "Diploma + industry track", "One of 6–8 tracks, with Pearson", tracks_body)
            + awards(x, y + 412, w))


out = sys.argv[1]
W, H, M = 1240, 700, 40
open(f"{out}/card.html", "w").write(page(W, H, layout(M, 112, W - 2 * M)))
# Banner: the same layout centred on a wide canvas, scaled 1.35x on the 3200x900 banner.
BW, S = 1400, 1.35
open(f"{out}/banner.html", "w").write(page(3200, 900, f'<g transform="scale({S})">{layout((3200 / S - BW) / 2, 70, BW)}</g>'))
