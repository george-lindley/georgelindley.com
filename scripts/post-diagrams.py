# The causal diagrams inside blog posts, drawn with dag.py. Each one is its post's banner drawing with the
# detail that point in the text needs, and every node's role named. Add a diagram here, then:
#   python3 scripts/post-diagrams.py            redraws every PNG (the post's markdown keeps pointing at the same file)
#   python3 scripts/post-diagrams.py ielts       only the ones whose path contains "ielts"
import sys
sys.dont_write_bytecode = True
from dag import Diagram, Link, Node, render

U = "src/assets/uploads/2026/"
W = 720         # every figure is drawn this wide, so its nodes and labels match the others in the same column

DIAGRAMS = {
    # AI post 1: the fork. Whatever made a student start AI that month could lower their scores anyway.
    U + "12/ai-penalty-2-same-month.png": Diagram((W, 290), {
        "off": Node((360, 62), "power", "Switching off", "confounder", measured=False, side="right"),
        "ai": Node((190, 190), "chat", "AI use", "treatment", hot=True),
        "score": Node((530, 190), "paper", "Exam score", "outcome", hot=True),
    }, [Link("off", "ai"), Link("off", "score"), Link("ai", "score", claim=True, dashed=True, mark="−20%?")],
        "Switching off, not measured, drives both AI use and exam score; the claimed link from AI use to exam score is in doubt"),

    # AI post 2: the better claim. AI lowers scores through the homework it does for the student.
    U + "12/ai-penalty-3-homework.png": Diagram((W, 215), {
        "ai": Node((150, 110), "chat", "AI use", "treatment", hot=True),
        "hw": Node((360, 110), "notebook", "Homework practice", "mediator", hot=True),
        "score": Node((570, 110), "paper", "Exam score", "outcome", hot=True),
    }, [Link("ai", "hw", claim=True), Link("hw", "score", claim=True),
         Link("ai", "score", dashed=True, via=(360, -20), mark="cross")],
        "AI use lowers homework practice, which lowers exam score; there is no direct link from AI use to exam score"),

    # IELTS: who sits the test is a collider; selecting on it links native English and education.
    U + "10/ielts-dag-selection.png": Diagram((W, 430), {
        "score": Node((360, 62), "paper", "IELTS score", "outcome", side="right"),
        "native": Node((150, 200), "language", "Native English", "treatment"),
        "edu": Node((570, 200), "cap", "Education", "other cause", measured=False),
        "sits": Node((360, 330), "funnel", "Who sits the test", "collider", hot=True),
        "visa": Node((600, 330), "passport", "Visa rule", "other cause", measured=False),
    }, [Link("native", "score"), Link("edu", "score"), Link("native", "sits"), Link("edu", "sits"), Link("visa", "sits"),
         Link("native", "edu", claim=True, dashed=True, head=False, mark="cross")],
        "Native English and education both lead to who sits the test, a collider, and to IELTS score; a visa rule also leads to who sits the test. Looking only at test takers links native English and education"),

    # Towns 1: what comparing averages assumes.
    U + "09/dag-ons-size-alone.png": Diagram((W, 170), {
        "size": Node((200, 70), "houses", "Town size", "treatment", hot=True),
        "score": Node((520, 70), "cap", "Education score", "outcome", hot=True),
    }, [Link("size", "score", claim=True)], "Town size leads to education score, and nothing else"),

    # Towns 2: what "control for everything" assumes: every variable a confounder.
    U + "09/dag-control-for-everything.png": Diagram((W, 420), {
        **{k: Node((120 + 120 * i, 95), icon, label, "confounder", side="above") for i, (k, icon, label) in enumerate([
            ("region", "pin", "Region"), ("dep", "coin", "Deprivation"), ("uni", "university", "University"),
            ("coast", "wave", "Coastal"), ("adult", "diploma", "Adult degrees")])},
        "size": Node((200, 320), "houses", "Town size", "treatment", hot=True),
        "score": Node((520, 320), "cap", "Education score", "outcome", hot=True),
    }, [Link(k, t) for k in ("region", "dep", "uni", "coast", "adult") for t in ("size", "score")]
        + [Link("size", "score", claim=True, mark="+0.59")],
        "Region, deprivation, university, coastal and adult degrees each treated as a confounder of town size and education score"),

    # Towns 3: the graph I'd defend. Deprivation is the mediator.
    U + "09/dag-deprivation-story.png": Diagram((W, 380), {
        "region": Node((140, 80), "pin", "Region", "confounder", side="right"),
        "coast": Node((540, 80), "wave", "Coastal", "other cause", side="left"),
        "size": Node((140, 240), "houses", "Town size", "treatment", hot=True, side="left"),
        "dep": Node((340, 240), "coin", "Deprivation", "mediator", hot=True),
        "score": Node((540, 240), "cap", "Education score", "outcome", hot=True, side="right"),
    }, [Link("region", "size"), Link("region", "dep"), Link("coast", "dep"),
         Link("size", "dep", claim=True), Link("dep", "score", claim=True), Link("size", "score", via=(340, 430))],
        "Region leads to town size and deprivation; town size leads to education score directly and through deprivation, the mediator; coastal leads to deprivation"),
}

if __name__ == "__main__":
    render({p: d for p, d in DIAGRAMS.items() if all(a in p for a in sys.argv[1:])})
