"""The site's causal diagrams: one set of pictograms, sizes and marks for every picture.

Describe a diagram as nodes and links (Diagram, Node, Link below), then
  svg(diagram)                 the drawing, for inlining in a page
  render({path: diagram})      PNGs for figures inside posts (2x, Poppins, dotted panel)
The homepage graph (home-graph.py) and the blog cards (card-pictograms.py) draw with the same pieces.
The rules for using them are in the causal-diagram skill.

Pictograms: drawn in a 32 x 32 box centred on the node, solid colour fills, a 2 px #2b2b2b outline with round
caps and joins, dark detail marks on top. Orange is reserved for the claim, so no pictogram uses it.
"""
import base64
import math
from dataclasses import dataclass
from pathlib import Path

ICONS = {
    # Behaviour: a power button.
    "power": '<circle r="14" fill="#a98cf0"/><path d="M-5.5 -4.5 A7.5 7.5 0 1 0 5.5 -4.5"/><path d="M0 -9.5 V-1"/>',
    # AI and technology: a chat bubble.
    "chat": '<path d="M-6 7 L-9 14 L1 7" fill="#7dbdf5"/><rect x="-14" y="-12" width="28" height="19" rx="5" fill="#7dbdf5"/>'
            '<path d="M-6 -2.5 h0.1 M0 -2.5 h0.1 M6 -2.5 h0.1" stroke-width="3"/>',
    # Scores and tests: an exam paper with a tick.
    "paper": '<rect x="-11" y="-14" width="22" height="28" rx="3" fill="#8fd483"/><path d="M-5 -7 H5 M-5 -1 H5"/><path d="M-5 7 L-2 10 L5 3"/>',
    # Learning and education: a graduation cap.
    "cap": '<path d="M-9 0.5 V8 Q0 14 9 8 V0.5" fill="#bfe8b6"/><path d="M-16 -3 L0 -10 L16 -3 L0 4 Z" fill="#58b04f"/>',
    # Selection: a funnel.
    "funnel": '<path d="M-14 -11 H14 L3 1 V12 L-3 8 V1 Z" fill="#5fcfc0"/>',
    # Place: two houses.
    "houses": '<path d="M3 11 V3 L9 -2 L15 3 V11 Z" fill="#ffd257"/><path d="M-15 11 V-2 L-6 -10 L3 -2 V11 Z" fill="#f59a86"/><path d="M-17 11 H17"/>',
    # Money and deprivation: a pound coin.
    "coin": '<circle r="13" fill="#ffd257"/><path d="M3.5 -5.5 A4 4 0 0 0 -3.5 -4 V6 M-6 1 H2 M-6 6 H6"/>',
    # Language: a letter tile.
    "language": '<rect x="-14" y="-12" width="28" height="24" rx="5" fill="#f58cc0"/>'
                '<path d="M-9 6 L-4.5 -6 L0 6 M-7.5 2 H-1.5"/><circle cx="6" cy="2.5" r="3.5"/><path d="M9.5 -1 V6"/>',
    # Work and the labour market: a briefcase.
    "briefcase": '<rect x="-14" y="-7" width="28" height="20" rx="3" fill="#c79a6b"/><path d="M-5 -7 V-11 H5 V-7"/><path d="M-14 1 H14"/>',
    # Analysis: a bar chart.
    "chart": '<rect x="-13" y="-2" width="7" height="14" rx="1" fill="#ffd257"/><rect x="-3.5" y="-12" width="7" height="24" rx="1" fill="#7dbdf5"/>'
             '<rect x="6" y="-6" width="7" height="18" rx="1" fill="#f59a86"/>',
    # Decisions: a signpost.
    # Place and region: a map pin.
    "pin": '<path d="M0 14 C-7 5 -11 0 -11 -4 A11 11 0 0 1 11 -4 C11 0 7 5 0 14 Z" fill="#f59a86"/><circle cy="-4" r="4" fill="#ffffff"/>',
    # Universities: a building with columns.
    "university": '<path d="M-15 -5 L0 -13 L15 -5 Z" fill="#7dbdf5"/><rect x="-13" y="-5" width="26" height="15" fill="#e8e3da"/><path d="M-8 -1 V7 M0 -1 V7 M8 -1 V7"/><path d="M-16 11 H16"/>',
    # The coast: a wave.
    "wave": '<path d="M-15 -3 Q-10 -9 -5 -3 T5 -3 T15 -3 V12 H-15 Z" fill="#7dbdf5"/><path d="M-15 5 Q-10 -1 -5 5 T5 5 T15 5"/>',
    # Qualifications: a certificate with a seal.
    "diploma": '<rect x="-15" y="-11" width="30" height="20" rx="3" fill="#f6e7b8"/><path d="M-9 -4 H6 M-9 1 H1"/><path d="M5 9 L4 15 L8 13 L12 15 L11 9"/><circle cx="8" cy="5" r="5" fill="#a98cf0"/>',
    # Rules and visas: a passport.
    "passport": '<rect x="-11" y="-14" width="22" height="28" rx="3" fill="#5fcfc0"/><circle cy="-3" r="6"/><path d="M-6 -3 H6 M0 -9 Q-3.5 -3 0 3 Q3.5 -3 0 -9"/><path d="M-5 8 H5"/>',
    # Homework and practice: a notebook and pencil.
    "notebook": '<rect x="-13" y="-14" width="20" height="28" rx="3" fill="#f6e7b8"/><path d="M-8 -7 H2 M-8 -2 H2 M-8 3 H-1"/><path d="M14 -9 L17 -6 L7 6 L3 7 L4 3 Z" fill="#ffd257"/>',
    "signpost": '<path d="M0 -14 V14"/><path d="M0 -11 H11 L15 -7 L11 -3 H0 Z" fill="#5fcfc0"/><path d="M0 0 H-11 L-15 4 L-11 8 H0 Z" fill="#a98cf0"/>',
}

# The sizes every diagram shares (homepage, cards, banners, in-post figures). The homepage shows them 1:1, in pixels;
# cards, banners and figures scale the whole drawing to fit their space.
R = 35                                              # node radius
LABEL = 15                                          # body text size
CLAIM, LINK = ("#E8944A", 2), ("#a9a6a0", 1.25)     # colour, line width
RING = {True: CLAIM, False: ("#bdbab4", 1.25)}      # on the claim's path, or not
GAP = 6                                             # between an arrow and the rings

GROUP = f'<g transform="scale({R / 32:.3f})" fill="none" stroke="#2b2b2b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{{}}</g>'


HEAD = 1.4              # arrowhead scale (the same as HEAD in src/lib/cards.ts)
ROLE = 13               # the role line under a label
INK, MUTED = "#555555", "#8f8b84"
PANEL = "#f8f7f5"


@dataclass
class Node:
    at: tuple                   # centre (x, y)
    icon: str                   # a key of ICONS
    label: str
    role: str                   # treatment, outcome, confounder, mediator, collider, other cause...
    hot: bool = False           # part of the claim on trial: orange ring
    measured: bool = True       # False: dashed ring, and "not measured" is added to the role
    side: str = "below"         # where the label sits: below, above, left, right


@dataclass
class Link:
    a: str
    b: str
    claim: bool = False         # orange, thicker
    dashed: bool = False        # a link in doubt, or one that only appears in the data
    via: tuple = None           # a control point, to bend the link round something
    mark: str = None            # "cross", "tick", or a short text shown in a pill (e.g. "-20%")
    struck: bool = False        # strike through the pill's text: the number is wrong
    head: bool = True


@dataclass
class Diagram:
    size: tuple                 # (width, height) in drawing units
    nodes: dict                 # id: Node
    links: list
    label: str = ""             # the SVG's accessible name


def _unit(p, q):
    d = math.dist(p, q)
    return (q[0] - p[0]) / d, (q[1] - p[1]) / d


def _link(link, nodes):
    a, b = nodes[link.a].at, nodes[link.b].at
    colour, width = CLAIM if link.claim else LINK
    toward_a, toward_b = link.via or b, link.via or a
    ua, ub = _unit(a, toward_a), _unit(b, toward_b)
    start = (a[0] + ua[0] * (R + GAP), a[1] + ua[1] * (R + GAP))
    tip = (b[0] + ub[0] * (R + GAP), b[1] + ub[1] * (R + GAP))
    back = 8 * HEAD * 0.6 if link.head else 0          # the line stops inside the head, so it never shows past the point
    end = (tip[0] + ub[0] * back, tip[1] + ub[1] * back)
    d = f"M{start[0]:.1f} {start[1]:.1f} " + (f"Q{link.via[0]} {link.via[1]} " if link.via else "L") + f"{end[0]:.1f} {end[1]:.1f}"
    dash = f' stroke-dasharray="{"7 7" if link.claim else "6 6"}"' if link.dashed else ""
    out = f'<path d="{d}" stroke="{colour}" stroke-width="{width}"{dash} fill="none"/>'
    if link.head:
        angle = math.degrees(math.atan2(-ub[1], -ub[0]))
        out += f'<path d="M-8 -4 L0 0 L-8 4 Z" transform="translate({tip[0]:.1f} {tip[1]:.1f}) rotate({angle:.1f}) scale({HEAD})" fill="{colour}"/>'
    if link.mark:
        mid = ((start[0] + 2 * link.via[0] + tip[0]) / 4, (start[1] + 2 * link.via[1] + tip[1]) / 4) if link.via \
            else ((start[0] + tip[0]) / 2, (start[1] + tip[1]) / 2)
        out += _mark(link, mid, colour)
    return out


def _mark(link, at, colour):
    x, y = at
    dark = "#8a4a10" if link.claim else "#5a5852"
    if link.mark in ("cross", "tick"):
        sign = "M-6 -6 L6 6 M6 -6 L-6 6" if link.mark == "cross" else "M-6 0 L-2 5 L7 -5"
        return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="#ffffff" stroke="{colour}" stroke-width="1.5"/>'
                f'<path d="{sign}" transform="translate({x:.1f} {y:.1f})" stroke="{dark}" stroke-width="2.25" stroke-linecap="round" stroke-linejoin="round" fill="none"/>')
    w = 9 * len(link.mark) + 22
    strike = ' text-decoration="line-through"' if link.struck else ""
    return (f'<rect x="{x - w / 2:.1f}" y="{y - 14:.1f}" width="{w}" height="28" rx="14" fill="#ffffff" stroke="{colour}" stroke-width="1.5"/>'
            f'<text x="{x:.1f}" y="{y + 5:.1f}" text-anchor="middle" font-size="14" font-weight="600" fill="{dark}"{strike}>{link.mark}</text>')


def _node(n):
    x, y = n.at
    colour, width = RING[n.hot]
    dash = "" if n.measured else ' stroke-dasharray="5 4"'
    role = n.role if n.measured else f"{n.role}, not measured"
    # (label x, label baseline, anchor); the role line sits 17 below the label
    lx, ly, anchor = {"below": (x, y + R + 21, "middle"), "above": (x, y - R - 28, "middle"),
                      "right": (x + R + 12, y - 2, "start"), "left": (x - R - 12, y - 2, "end")}[n.side]
    return (f'<circle cx="{x}" cy="{y}" r="{R}" fill="#ffffff" stroke="{colour}" stroke-width="{width}"{dash}/>'
            f'<g transform="translate({x} {y})">{GROUP.format(ICONS[n.icon])}</g>'
            f'<text x="{lx}" y="{ly}" text-anchor="{anchor}" font-size="{LABEL}" fill="{INK}">{n.label}</text>'
            f'<text x="{lx}" y="{ly + 17}" text-anchor="{anchor}" font-size="{ROLE}" fill="{MUTED}">{role}</text>')


def svg(d: Diagram, panel=True) -> str:
    """The diagram as an SVG string. With panel, it sits on the site's dotted panel."""
    w, h = d.size
    back = (f'<defs><pattern id="dots" width="20" height="20" patternUnits="userSpaceOnUse"><circle cx="10" cy="10" r="1.2" fill="#dddad4"/></pattern></defs>'
            f'<rect width="{w}" height="{h}" fill="{PANEL}"/><rect width="{w}" height="{h}" fill="url(#dots)"/>') if panel else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{d.label}" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="Poppins, sans-serif">{back}'
            + "".join(_link(l, d.nodes) for l in d.links) + "".join(_node(n) for n in d.nodes.values()) + "</svg>")


def render(diagrams: dict, scale=2):
    """Write each diagram to its path as a PNG, at scale x its drawing size, with the site's Poppins."""
    from playwright.sync_api import sync_playwright
    root = Path(__file__).resolve().parent.parent
    fonts = {w: next((root / ".astro/fonts").glob(f"font-poppins-{w}-normal-latin-*.woff2"), None) for w in (400, 600)}
    assert all(fonts.values()), "Poppins not found in .astro/fonts: run `npx astro build` once"
    # embedded, because a page given as a string may not load fonts from disk
    face = "".join(f"@font-face{{font-family:Poppins;font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(p.read_bytes()).decode()})}}"
                   for w, p in fonts.items())
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        for path, d in diagrams.items():
            page = browser.new_page(viewport={"width": d.size[0], "height": d.size[1]}, device_scale_factor=scale)
            page.set_content(f"<style>{face}body{{margin:0}}svg{{display:block}}</style>{svg(d)}")
            assert page.evaluate("document.fonts.ready.then(() => document.fonts.check('15px Poppins'))"), "Poppins did not load"
            page.wait_for_timeout(200)
            page.screenshot(path=str(root / path), clip={"x": 0, "y": 0, "width": d.size[0], "height": d.size[1]})
            page.close()
            print(path)
        browser.close()
