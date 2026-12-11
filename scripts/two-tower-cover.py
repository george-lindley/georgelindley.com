# Generates the two-tower cover/banner for the neural-network tender project: python3 scripts/two-tower-cover.py <outdir>, then screenshot the HTML with headless Chrome.
"""Draw the two-tower cover (1720x1000) and banner (3200x900) as HTML pages for headless Chrome."""
import random, sys

FONTS = "/Users/george/Desktop/programming/projects/georgelindley.com/dist/_astro/fonts"
OR, ORL = "#fa953d", "#fde3cc"   # tender tower
TE, TEL = "#1f9e89", "#cdeee8"   # supplier tower
INK = "#262626"

def chip(x, y, label, col, light):
    w = len(label) * 12.5 + 44
    return (f'<rect x="{x-w/2}" y="{y-24}" width="{w}" height="48" rx="24" fill="{light}" stroke="{col}" stroke-width="2.5"/>'
            f'<text x="{x}" y="{y+8}" text-anchor="middle" font-size="22" font-weight="500" fill="{INK}">{label}</text>')

def tower(cx, col, light, chips, name, seed):
    rnd = random.Random(seed)
    out = []
    chip_pos = [(cx - 125, 840), (cx + 125, 840), (cx - 125, 905), (cx + 125, 905)]
    layers = [(720, 7), (590, 5), (470, 3)]
    pts = [[(cx + (i - (n - 1) / 2) * 70, y) for i in range(n)] for y, n in layers]
    vec_y, cells = 350, 8
    vec = [(cx + (i - (cells - 1) / 2) * 44, vec_y) for i in range(cells)]
    # connections
    lines = []
    for (x, y) in chip_pos:
        for (a, b) in pts[0]: lines.append((x, y - 24, a, b))
    for L in range(len(pts) - 1):
        for (x, y) in pts[L]:
            for (a, b) in pts[L + 1]: lines.append((x, y, a, b))
    for (x, y) in pts[-1]:
        for (a, b) in vec: lines.append((x, y, a, b + 20))
    for x1, y1, x2, y2 in lines:
        out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-opacity="0.22" stroke-width="2"/>')
    for layer in pts:
        for (x, y) in layer:
            out.append(f'<circle cx="{x:.1f}" cy="{y}" r="17" fill="{light}" stroke="{col}" stroke-width="3"/>')
    for (x, y) in vec:
        op = 0.25 + 0.75 * rnd.random()
        out.append(f'<rect x="{x-19:.1f}" y="{y-20}" width="38" height="40" rx="6" fill="{col}" fill-opacity="{op:.2f}" stroke="{col}" stroke-width="2"/>')
    for (x, y), lab in zip(chip_pos, chips):
        out.append(chip(x, y, lab, col, light))
    out.append(f'<text x="{cx}" y="{290}" text-anchor="middle" font-size="24" font-weight="600" letter-spacing="3" fill="{col}">{name}</text>')
    return "".join(out)

def diagram():
    A, B = 470, 1250
    parts = [tower(A, OR, ORL, ["Arabic title", "Agency", "Category", "Region"], "TENDER", 1),
             tower(B, TE, TEL, ["Past bids", "Categories", "Agencies", "Regions"], "SUPPLIER", 2)]
    sx, sy = 860, 140
    parts.append(f'<path d="M{A},{262} C{A},{180} {sx-260},{sy} {sx-150},{sy}" fill="none" stroke="{OR}" stroke-width="5" stroke-linecap="round"/>')
    parts.append(f'<path d="M{B},{262} C{B},{180} {sx+260},{sy} {sx+150},{sy}" fill="none" stroke="{TE}" stroke-width="5" stroke-linecap="round"/>')
    parts.append(f'<rect x="{sx-150}" y="{sy-50}" width="300" height="100" rx="50" fill="{INK}"/>'
                 f'<text x="{sx}" y="{sy-8}" text-anchor="middle" font-size="20" font-weight="500" letter-spacing="2" fill="#bdbdbd">FIT SCORE</text>'
                 f'<text x="{sx}" y="{sy+32}" text-anchor="middle" font-size="36" font-weight="600" fill="#fff">0.92</text>')
    return "".join(parts)

def ranked(x0, y0):
    """A ranked shortlist, for the banner's right-hand side."""
    out = [f'<text x="{x0}" y="{y0}" font-size="24" font-weight="600" letter-spacing="3" fill="{INK}">THIS WEEK\'S SHORTLIST</text>']
    for i, (w, s) in enumerate([(560, "0.92"), (500, "0.88"), (430, "0.81"), (350, "0.74"), (270, "0.66")]):
        y = y0 + 50 + i * 90
        out.append(f'<text x="{x0}" y="{y+40}" font-size="28" font-weight="600" fill="#b3b3b3">{i+1:02d}</text>'
                   f'<rect x="{x0+70}" y="{y}" width="{w}" height="56" rx="12" fill="{OR}" fill-opacity="{1-i*0.15:.2f}"/>'
                   f'<text x="{x0+70+w+20}" y="{y+38}" font-size="26" font-weight="600" fill="{INK}">{s}</text>')
    return "".join(out)

def stack(x0, y0):
    """Incoming tenders, for the banner's left-hand side."""
    out = [f'<text x="{x0}" y="{y0}" font-size="24" font-weight="600" letter-spacing="3" fill="{INK}">13,511 OPEN TENDERS</text>']
    rnd = random.Random(7)
    for r in range(6):
        for c in range(6):
            x, y = x0 + c * 92, y0 + 40 + r * 92
            col = OR if rnd.random() < 0.12 else "#d9d9d6"
            out.append(f'<rect x="{x}" y="{y}" width="76" height="76" rx="10" fill="#fff" stroke="{col}" stroke-width="2.5"/>'
                       f'<rect x="{x+14}" y="{y+20}" width="48" height="7" rx="3.5" fill="{col}"/>'
                       f'<rect x="{x+14}" y="{y+36}" width="34" height="7" rx="3.5" fill="#e6e6e3"/>'
                       f'<rect x="{x+14}" y="{y+52}" width="40" height="7" rx="3.5" fill="#e6e6e3"/>')
    return "".join(out)

def page(w, h, body):
    faces = "".join(f'@font-face{{font-family:P;src:url("file://{FONTS}/{f}") format("woff2");font-weight:{wt};}}'
                    for f, wt in [("5fd18dd3e8b9ea31.woff2", 400), ("0599676d03ac86db.woff2", 500), ("5f6be5370034c958.woff2", 600)])
    bg = 'background:radial-gradient(circle,#dcdcd8 1.6px,transparent 2px) 0 0/26px 26px,#fafaf9;'
    return (f'<html><head><style>{faces}html,body{{margin:0}}body{{width:{w}px;height:{h}px;{bg}font-family:P}}</style></head>'
            f'<body><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="P">{body}</svg></body></html>')

out = sys.argv[1]
open(f"{out}/cover.html", "w").write(page(1720, 1000, diagram()))
banner = (f'<g transform="translate(60,170)">{stack(0,0)}</g>'
          f'<g transform="translate({1600-1720*0.9/2:.0f},0) scale(0.9)">{diagram()}</g>'
          f'<g transform="translate(2420,200)">{ranked(0,0)}</g>')
open(f"{out}/banner.html", "w").write(page(3200, 900, banner))

# Card version: fewer, larger parts, shaped for the portfolio card's 16:9 inset.
def card_tower(cx, col, light, chips, name, seed):
    rnd = random.Random(seed)
    out = []
    chip_pos = [(cx - 115, 600), (cx + 115, 600)]
    pts = [[(cx + (i - (n - 1) / 2) * 78, y) for i in range(n)] for y, n in [(480, 5), (370, 3)]]
    vec = [(cx + (i - 2.5) * 52, 260) for i in range(6)]
    lines = [(x, y - 28, a, b) for (x, y) in chip_pos for (a, b) in pts[0]]
    lines += [(x, y, a, b) for (x, y) in pts[0] for (a, b) in pts[1]]
    lines += [(x, y, a, b + 24) for (x, y) in pts[1] for (a, b) in vec]
    out += [f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-opacity="0.3" stroke-width="3"/>' for x1, y1, x2, y2 in lines]
    out += [f'<circle cx="{x}" cy="{y}" r="22" fill="{light}" stroke="{col}" stroke-width="4"/>' for layer in pts for (x, y) in layer]
    for (x, y) in vec:
        out.append(f'<rect x="{x-23}" y="{y-24}" width="46" height="48" rx="8" fill="{col}" fill-opacity="{0.3 + 0.7 * rnd.random():.2f}" stroke="{col}" stroke-width="3"/>')
    for (x, y), lab in zip(chip_pos, chips):
        w = len(lab) * 15 + 50
        out.append(f'<rect x="{x-w/2}" y="{y-28}" width="{w}" height="56" rx="28" fill="{light}" stroke="{col}" stroke-width="3"/>'
                   f'<text x="{x}" y="{y+10}" text-anchor="middle" font-size="26" font-weight="500" fill="{INK}">{lab}</text>')
    out.append(f'<text x="{cx}" y="200" text-anchor="middle" font-size="28" font-weight="600" letter-spacing="4" fill="{col}">{name}</text>')
    return "".join(out)

def card():
    A, B, sx, sy = 330, 910, 620, 80
    return (card_tower(A, OR, ORL, ["Arabic text", "Agency"], "TENDER", 1)
            + card_tower(B, TE, TEL, ["Past bids", "Categories"], "SUPPLIER", 2)
            + f'<path d="M{A},170 C{A},110 {sx-200},{sy} {sx-130},{sy}" fill="none" stroke="{OR}" stroke-width="6" stroke-linecap="round"/>'
            + f'<path d="M{B},170 C{B},110 {sx+200},{sy} {sx+130},{sy}" fill="none" stroke="{TE}" stroke-width="6" stroke-linecap="round"/>'
            + f'<rect x="{sx-130}" y="{sy-48}" width="260" height="96" rx="48" fill="{INK}"/>'
            + f'<text x="{sx}" y="{sy-8}" text-anchor="middle" font-size="20" font-weight="500" letter-spacing="2" fill="#bdbdbd">FIT SCORE</text>'
            + f'<text x="{sx}" y="{sy+30}" text-anchor="middle" font-size="36" font-weight="600" fill="#fff">0.92</text>')

open(f"{out}/card.html", "w").write(page(1240, 660, card()))
