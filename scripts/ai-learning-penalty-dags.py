# Causal maps for the blog post on the "generative AI learning penalty" study, in the Causal Blocks style.
#   python3 scripts/ai-learning-penalty-dags.py <outdir>   writes <name>.html per map; screenshot each with headless
#   Chrome at 2x (the HTML loads the site's Poppins from dist/, so build the site first).
# Roles use the Causal Blocks colours; a dashed block is something nobody measured, a dashed arrow is the arrow in question.
import sys

FONTS = "/Users/george/Desktop/programming/projects/georgelindley.com/dist/_astro/fonts"
INK, PAPER = "#1C1F26", "#FAF6EE"
ROLE = {"treatment": "#FF8A1F", "outcome": "#00B386", "confounder": "#1E90FF", "mediator": "#A24BD8",
        "collider": "#F03E3E", "plain": "#B4BCBC"}
W, H = 200, 64
FONT = 'font-family="P"'


def block(n):
    x, y = n["at"]
    hidden = n.get("hidden")
    fill = PAPER if hidden else ROLE[n.get("role", "plain")]
    light = n.get("role") in ("confounder", "mediator", "collider") and not hidden
    lines = n["name"].split("\n")
    y0 = y + H / 2 - (len(lines) - 1) * 10 + 6
    text = "".join(f'<text x="{x + W/2}" y="{y0 + i*20}" text-anchor="middle" {FONT} font-size="17" font-weight="600" '
                   f'fill="{"#fff" if light else INK}">{t}</text>' for i, t in enumerate(lines))
    dash = 'stroke-dasharray="7 6"' if hidden else ""
    return f'<rect x="{x}" y="{y}" width="{W}" height="{H}" rx="12" fill="{fill}" stroke="{INK}" stroke-width="3" {dash}/>{text}'


def edge(a, b, dashed=False, label=None, label_at=None):
    (ax, ay), (bx, by) = a["at"], b["at"]
    acx, acy, bcx, bcy = ax + W/2, ay + H/2, bx + W/2, by + H/2
    dx, dy = bcx - acx, bcy - acy

    def clip(cx, cy, dx, dy):  # where the centre line leaves a block
        tx = (W/2 + 6) / abs(dx) if dx else 9e9
        ty = (H/2 + 6) / abs(dy) if dy else 9e9
        t = min(tx, ty)
        return cx + dx * t, cy + dy * t
    x1, y1 = clip(acx, acy, dx, dy)
    x2, y2 = clip(bcx, bcy, -dx, -dy)
    dash = 'stroke-dasharray="7 6"' if dashed else ""
    out = f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="3" marker-end="url(#a)" {dash}/>'
    if label:
        mx, my = label_at or ((x1 + x2) / 2, (y1 + y2) / 2)
        out += (f'<text x="{mx:.1f}" y="{my + 5:.1f}" text-anchor="middle" {FONT} font-size="14" font-weight="500" '
                f'fill="{INK}" paint-order="stroke" stroke="{PAPER}" stroke-width="8">{label}</text>')
    return out


def page(title, nodes, edges, size):
    w, h = size
    faces = "".join(f'@font-face{{font-family:P;src:url("file://{FONTS}/{f}") format("woff2");font-weight:{wt};}}'
                    for f, wt in [("5fd18dd3e8b9ea31.woff2", 400), ("0599676d03ac86db.woff2", 500), ("5f6be5370034c958.woff2", 600)])
    body = "".join(edge(nodes[a], nodes[b], *rest) for a, b, *rest in edges) + "".join(block(n) for n in nodes.values())
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
           f'<defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
           f'<path d="M0 0 L10 5 L0 10 Z" fill="{INK}"/></marker></defs>'
           f'<rect width="{w}" height="{h}" fill="{PAPER}"/>'
           f'<text x="28" y="40" {FONT} font-size="20" font-weight="600" fill="{INK}">{title}</text>{body}</svg>')
    return f'<html><head><style>{faces}html,body{{margin:0}}</style></head><body>{svg}</body></html>'


T = lambda at, name="AI use": {"name": name, "role": "treatment", "at": at}
Y = lambda at, name="Exam score": {"name": name, "role": "outcome", "at": at}

MAPS = {
    "1-who-chose": ("1. Who chose? The students did",
        {"u": {"name": "Self-discipline,\nhome, habits", "hidden": True, "role": "confounder", "at": (290, 76)},
         "t": T((50, 226)), "y": Y((530, 226))},
        [("u", "t"), ("u", "y"), ("t", "y", True)], (780, 330)),
    "2-same-month": ("What changes in the month a student starts AI?",
        {"u": {"name": "Switching off\n(not measured)", "hidden": True, "role": "confounder", "at": (290, 76)},
         "t": T((50, 226), "Starts AI\nthis month"), "y": Y((530, 226), "Exam score\nfalls")},
        [("u", "t"), ("u", "y"), ("t", "y", True)], (780, 330)),
    "3-recalled-date": ("Problem 2: the start month is remembered afterwards",
        {"t": {"name": "Real AI use", "hidden": True, "role": "treatment", "at": (50, 76)},
         "y": Y((530, 76), "Falling grades"),
         "r": {"name": "Reported\nstart month", "role": "treatment", "at": (290, 226)}},
        [("t", "r"), ("y", "r", False, "anchors the memory", (640, 200)), ("t", "y", True)], (780, 330)),
    "4-outsourcer-split": ("4. The 80% split sorts students by a result of AI use",
        {"t": T((50, 76)), "c": {"name": "Labelled\n'outsourcer'", "role": "collider", "at": (290, 76)},
         "e": {"name": "Effort,\nmotivation", "hidden": True, "at": (530, 76)}, "y": Y((530, 226))},
        [("t", "c"), ("e", "c"), ("e", "y"), ("t", "y", True)], (780, 330)),
}

out = sys.argv[1]
for name, (title, nodes, edges, size) in MAPS.items():
    open(f"{out}/{name}.html", "w").write(page(title, nodes, edges, size))
print("\n".join(f"{n} {s[3][0]}x{s[3][1]}" for n, s in MAPS.items()))
