# The pictogram set for the blog card images (src/assets/cards/*.svg; spec: blog card handoff).
# One rule for every icon: drawn inside a 32 x 32 box centred on the node, solid colour fills, a 2 px #2b2b2b
# outline with round caps and joins, and dark detail marks on top. Orange is reserved for the claim, so never used here.
#   python3 scripts/card-pictograms.py   rewrites the pictogram inside every node of the card SVGs, by node position.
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

GROUP = '<g fill="none" stroke="#2b2b2b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{}</g>'

# Which pictogram sits at which node, per card (node centres from the card's translate()).
CARDS = {
    "does-ai-really-lower-exam-scores-by-20-percent": {(320, 58): "power", (150, 158): "chat", (490, 158): "paper"},
    "why-native-english-speakers-dont-top-ielts": {(170, 60): "language", (470, 60): "cap", (320, 160): "funnel"},
    "do-small-towns-really-provide-better-education-a-uk-detective-story": {(130, 126): "houses", (320, 126): "coin", (510, 126): "cap"},
}

if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent / "src/assets/cards"
    node = re.compile(r'(<g transform="translate\((\d+) (\d+)\)"><circle r="\d+"[^>]*/>)<g fill="none"[^>]*>.*?</g></g>')
    for name, icons in CARDS.items():
        path = root / f"{name}.svg"
        svg = path.read_text()
        seen = []
        def swap(m):
            at = (int(m[2]), int(m[3]))
            seen.append(at)
            return m[1] + GROUP.format(ICONS[icons[at]]) + "</g>"
        svg = node.sub(swap, svg)
        assert sorted(seen) == sorted(icons), (name, seen)
        path.write_text(svg)
        print(name, len(seen), "nodes")
