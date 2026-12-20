# Redraws Figure 2, panel C (right) of Strömberg, Lei and Wu (2026), "The Generative AI Learning Penalty",
# for the blog post. The points were read from the PDF's vector drawing (page 31), from each marker's centre and the
# axis tick positions, so they match the published figure to well under a tenth of a point.
#   python3 scripts/ai-learning-penalty-chart.py <outdir>   writes chart.html; screenshot at 2x, 780x490.
import sys

FONTS = "/Users/george/Desktop/programming/projects/georgelindley.com/dist/_astro/fonts"
# (month since reported start, students who started AI, never-AI comparison); 100 = baseline exam score.
DATA = [(-10, 99.97, 99.79), (-9, 99.99, 99.75), (-8, 100.08, 99.84), (-7, 100.16, 99.95), (-6, 100.40, 100.10),
        (-5, 100.45, 100.28), (-4, 100.54, 100.40), (-3, 100.72, 100.54), (-2, 100.91, 100.78), (-1, 101.07, 101.02),
        (0, 99.77, 101.14), (1, 98.21, 101.16), (2, 92.52, 101.18), (3, 88.70, 101.25), (4, 83.95, 101.30),
        (5, 81.53, 101.27), (6, 81.00, 101.31), (7, 80.99, 101.29), (8, 81.29, 101.25), (9, 81.72, 101.34),
        (10, 81.65, 101.32)]
INK, TEXT, MUTED, GRID, SURFACE = "#1C1F26", "#4a4f5a", "#7d828c", "#e6e1d6", "#FAF6EE"
AI, NEVER = "#D4660A", "#2F6FBF"   # validated pair (validate_palette.js, light, on #FAF6EE): all checks pass

W, H = 780, 490
L, R, T, B = 64, 150, 96, 96          # plot margins: room on the right for the end labels
x = lambda m: L + (m + 10) / 20 * (W - L - R)
y = lambda v: T + (104 - v) / (104 - 78) * (H - T - B)
F = 'font-family="P"'

out = []
for v in (80, 85, 90, 95, 100):
    out.append(f'<line x1="{L}" x2="{W-R}" y1="{y(v)}" y2="{y(v)}" stroke="{GRID}" stroke-width="1"/>'
               f'<text x="{L-10}" y="{y(v)+4}" text-anchor="end" {F} font-size="13" fill="{MUTED}">{v}</text>')
for m in range(-10, 11, 2):
    out.append(f'<text x="{x(m)}" y="{H-B+22}" text-anchor="middle" {F} font-size="13" fill="{MUTED}">{m}</text>')
out.append(f'<text x="{(L+W-R)/2}" y="{H-B+48}" text-anchor="middle" {F} font-size="13" fill="{TEXT}">'
           f'Months since the student says they started using AI</text>')
# The reported start month.
out.append(f'<line x1="{x(0)}" x2="{x(0)}" y1="{T-8}" y2="{H-B}" stroke="{INK}" stroke-width="1" stroke-opacity="0.35"/>'
           f'<text x="{x(0)}" y="{T-14}" text-anchor="middle" {F} font-size="12.5" font-weight="500" fill="{TEXT}">Reported start month</text>')


def series(col, idx):
    pts = " ".join(f"{x(d[0]):.1f},{y(d[idx]):.1f}" for d in DATA)
    s = f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>'
    s += "".join(f'<circle cx="{x(d[0]):.1f}" cy="{y(d[idx]):.1f}" r="4" fill="{col}" stroke="{SURFACE}" stroke-width="2"/>' for d in DATA)
    return s


out.append(series(NEVER, 2))
out.append(series(AI, 1))
# End labels (text in text ink; the dot beside it carries the colour).
for idx, col, name in ((2, NEVER, "Never used AI"), (1, AI, "Started AI")):
    v = DATA[-1][idx]
    out.append(f'<text x="{x(10)+12}" y="{y(v)-2}" {F} font-size="13.5" font-weight="600" fill="{INK}">{name}</text>'
               f'<text x="{x(10)+12}" y="{y(v)+15}" {F} font-size="13" fill="{TEXT}">{v:.0f}</text>')
# The gap, months 6 to 10.
gx = x(7.5)
out.append(f'<line x1="{gx}" x2="{gx}" y1="{y(101.3)+9}" y2="{y(81.1)-9}" stroke="{INK}" stroke-width="1.2"/>'
           f'<path d="M{gx-4},{y(101.3)+9} H{gx+4} M{gx-4},{y(81.1)-9} H{gx+4}" stroke="{INK}" stroke-width="1.2"/>'
           f'<text x="{gx+8}" y="{y(91.2)+5}" {F} font-size="14" font-weight="600" fill="{INK}">about 20% lower</text>')
title = (f'<text x="24" y="34" {F} font-size="19" font-weight="600" fill="{INK}">Exam scores before and after starting AI</text>'
         f'<text x="24" y="58" {F} font-size="13" fill="{TEXT}">Monthly closed-book exams. 100 = the group\'s score before AI.</text>')
src = (f'<text x="24" y="{H-12}" {F} font-size="11.5" fill="{MUTED}">Redrawn from Strömberg, Lei and Wu (2026), '
       f'The Generative AI Learning Penalty, Figure 2, panel C.</text>')

faces = "".join(f'@font-face{{font-family:P;src:url("file://{FONTS}/{f}") format("woff2");font-weight:{wt};}}'
                for f, wt in [("5fd18dd3e8b9ea31.woff2", 400), ("0599676d03ac86db.woff2", 500), ("5f6be5370034c958.woff2", 600)])
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
       f'<rect width="{W}" height="{H}" fill="{SURFACE}"/>{title}{"".join(out)}{src}</svg>')
open(f"{sys.argv[1]}/chart.html", "w").write(f'<html><head><style>{faces}html,body{{margin:0}}</style></head><body>{svg}</body></html>')
