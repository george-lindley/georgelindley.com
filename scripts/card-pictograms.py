# The pictogram set for the blog card images (src/assets/cards/*.svg; spec: blog card handoff).
# One rule for every icon: drawn inside a 32 x 32 box centred on the node, solid colour fills, a 2 px #2b2b2b
# outline with round caps and joins, and dark detail marks on top. Orange is reserved for the claim, so never used here.
#   python3 scripts/card-pictograms.py   applies the shared sizes below to every card drawing: rings, pictograms,
#   arrows and labels are redone around the node centres. Run scripts/home-graph.py after changing a size too.
import math
import re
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
    "signpost": '<path d="M0 -14 V14"/><path d="M0 -11 H11 L15 -7 L11 -3 H0 Z" fill="#5fcfc0"/><path d="M0 0 H-11 L-15 4 L-11 8 H0 Z" fill="#a98cf0"/>',
}

# The sizes every diagram shares (homepage, cards, banners). The homepage shows them 1:1, in pixels;
# cards and banners scale the whole drawing to fit (styles/cards.css).
R = 35                                              # node radius
LABEL = 15                                          # body text size
CLAIM, LINK = ("#E8944A", 2), ("#a9a6a0", 1.25)     # colour, line width
RING = {True: CLAIM, False: ("#bdbab4", 1.25)}      # on the claim's path, or not
GAP = 6                                             # between an arrow and the rings

GROUP = f'<g transform="scale({R / 32:.3f})" fill="none" stroke="#2b2b2b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{{}}</g>'

# Which pictogram sits at which node, per card (node centres from the card's translate()).
CARDS = {
    "does-ai-really-lower-exam-scores-by-20-percent": {(320, 58): "power", (150, 158): "chat", (490, 158): "paper"},
    "why-native-english-speakers-dont-top-ielts": {(170, 60): "language", (470, 60): "cap", (320, 160): "funnel"},
    "do-small-towns-really-provide-better-education-a-uk-detective-story": {(130, 126): "houses", (320, 126): "coin", (510, 126): "cap"},
}

NODE = re.compile(r'<g transform="translate\((\d+) (\d+)\)"><circle r="\d+"[^>]*stroke="(#\w+)"[^>]*/><g [^>]*fill="none"[^>]*>.*?</g></g>')
ARROW = re.compile(r'<path d="([^"]+)" stroke="(#E8944A|#a9a6a0)" stroke-width="[\d.]+"([^>]*)/>')
TEXT = re.compile(r'<text x="(\d+)" y="(\d+)" text-anchor="(start|middle)" font-size="\d+" fill="currentColor">')


def resize(svg, icons):
    """One card drawing with every node, arrow and label at the shared sizes."""
    centres = [(int(x), int(y)) for x, y, _ in NODE.findall(svg)]
    assert sorted(centres) == sorted(icons), centres
    nearest = lambda x, y: min(centres, key=lambda c: math.dist(c, (x, y)))

    def node(m):
        colour, width = RING[m[3] == CLAIM[0]]
        return (f'<g transform="translate({m[1]} {m[2]})"><circle r="{R}" fill="#ffffff" stroke="{colour}" stroke-width="{width}"/>'
                f'{GROUP.format(ICONS[icons[int(m[1]), int(m[2])]])}</g>')

    def arrow(m):
        d, colour, rest = m.groups()
        width = dict([CLAIM, LINK])[colour]
        n = [float(v) for v in re.findall(r"-?[\d.]+", d)]
        a, b = nearest(*n[:2]), nearest(*n[-2:])
        tip = 2 * width if "marker-end" in rest else 0      # an arrowhead's point sits this far past its line
        def off(c, towards, dist):
            k = dist / math.dist(c, towards)
            return f"{c[0] + (towards[0] - c[0]) * k:.1f} {c[1] + (towards[1] - c[1]) * k:.1f}"
        if "Q" in d:                                        # a curve leaves and arrives at its own angle
            d = f"M{off(a, n[:2], R + GAP)} Q{n[2]:g} {n[3]:g} {off(b, n[-2:], R + GAP + tip)}"
        else:
            d = f"M{off(a, b, R + GAP)} L{off(b, a, R + GAP + tip)}"
        return f'<path d="{d}" stroke="{colour}" stroke-width="{width}"{rest}/>'

    def text(m):
        x, y, anchor = int(m[1]), int(m[2]), m[3]
        cx, cy = nearest(x, y)
        x, y = (cx + R + 12, cy + 5) if anchor == "start" else (x, cy + R + 21)
        return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{LABEL}" fill="currentColor">'

    return TEXT.sub(text, ARROW.sub(arrow, NODE.sub(node, svg)))


if __name__ == "__main__":
    for name, icons in CARDS.items():
        path = Path(__file__).resolve().parent.parent / f"src/assets/cards/{name}.svg"
        path.write_text(resize(path.read_text(), icons))
        print(name)
