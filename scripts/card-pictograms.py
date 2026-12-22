# Keeps the blog card drawings (src/assets/cards/*.svg) in step with the shared pictograms and sizes in dag.py.
#   python3 scripts/card-pictograms.py   applies the shared sizes below to every card drawing: rings, pictograms,
#   arrows and labels are redone around the node centres. Run scripts/home-graph.py after changing a size too.
import math
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
from dag import CLAIM, GAP, GROUP, ICONS, LABEL, LINK, R, RING  # the shared pictograms and sizes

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
