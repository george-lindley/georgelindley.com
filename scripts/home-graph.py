# Draws the homepage graph (src/assets/about-graph.svg) with the blog cards' pictograms.
#   python3 scripts/home-graph.py
# One unit is about one screen pixel: the drawing is as tall as the text beside it, so its sizes can be read
# against the page's type (body 15px). It should stay quieter than the text.
import math, sys
from pathlib import Path
sys.dont_write_bytecode = True
from importlib import import_module
pics = import_module("card-pictograms")

W, H = 270, 660
R = 25                          # node radius
LABEL = 14                      # just under body size; colour is inherited from the page's body text
CLAIM, LINK = ("#E8944A", 2), ("#a9a6a0", 1.25)
RING = {True: CLAIM, False: ("#bdbab4", 1.25)}
HEAD = 1.25                     # arrowhead scale: 10 units long, the same for every line
GAP = 6                         # space between an arrow and the rings

# id: (x, y), pictogram, label, on the orange path?, label side
NODES = {
    "edu": ((27, 27), "cap", "Education data", True, "right"),
    "lab": ((212, 138), "briefcase", "Labour market", False, "above"),
    "ana": ((44, 262), "chart", "Analytics", True, "right"),
    "gen": ((220, 432), "chat", "GenAI products", True, "left"),
    "dec": ((70, H - 27), "signpost", "Better decisions", True, "right"),
}
EDGES = [("edu", "ana", CLAIM), ("lab", "ana", LINK), ("ana", "gen", CLAIM), ("gen", "dec", CLAIM)]


def edge(i, a, b, style):
    (x1, y1), (x2, y2), (colour, width) = NODES[a][0], NODES[b][0], style
    d = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / d, (y2 - y1) / d
    tip = R + GAP                       # distance of the arrow's point from the target's centre
    end = tip + 8 * HEAD * 0.6          # the line stops inside the head, so it never shows past the point
    tx, ty = x2 - ux * tip, y2 - uy * tip
    line = f"M{x1 + ux * tip:.1f} {y1 + uy * tip:.1f} L{x2 - ux * end:.1f} {y2 - uy * end:.1f}"
    return (f'<g class="edge" style="--i:{i}"><path class="stroke" d="{line}" pathLength="1" stroke="{colour}" stroke-width="{width}" fill="none"/>'
            f'<path class="head" d="M-8 -4 L0 0 L-8 4 Z" transform="translate({tx:.1f} {ty:.1f}) rotate({math.degrees(math.atan2(uy, ux)):.1f}) scale({HEAD})" fill="{colour}"/></g>')


def node(i, key):
    (x, y), icon, label, hot, side = NODES[key]
    colour, width = RING[hot]
    lx, ly, anchor = {"right": (x + R + 11, y + 5, "start"), "left": (x - R - 11, y + 5, "end"), "above": (x, y - R - 11, "middle")}[side]
    return (f'<g class="node" style="--i:{i}"><circle cx="{x}" cy="{y}" r="{R}" fill="#ffffff" stroke="{colour}" stroke-width="{width}"/>'
            f'<g transform="translate({x} {y}) scale({R / 32:.2f})">{pics.GROUP.format(pics.ICONS[icon])}</g>'
            f'<text x="{lx}" y="{ly}" text-anchor="{anchor}" font-size="{LABEL}" fill="currentColor">{label}</text></g>')


svg = (f'<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Education data and the labour market feed analytics, which powers GenAI products and better decisions" '
       f'viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid meet" class="about-graph">'
       + "".join(edge(i, *e) for i, e in enumerate(EDGES)) + "".join(node(i, k) for i, k in enumerate(NODES)) + "</svg>\n")
(Path(__file__).resolve().parent.parent / "src/assets/about-graph.svg").write_text(svg)
