// Hand-drawn card images for blog posts: src/assets/cards/<post id>.svg (see the blog card spec).
// Returned as SVG markup so pages inline it: it picks up the site font, and its arrows draw themselves in
// (styles/cards.css). The files stay plain drawings; everything the animation needs is added here at build time.
const cards = import.meta.glob<string>('../assets/cards/*.svg', { query: '?raw', import: 'default', eager: true });

/** The post's drawn card, or undefined. `wide` shows the full 640-unit drawing (for the post banner) instead of the card crop. */
export function cardSvg(postId: string, { wide = false } = {}): string | undefined {
  const svg = cards[`../assets/cards/${postId}.svg`];
  if (!svg) return undefined;
  const animated = animate(svg, postId);
  return wide ? animated.replace('viewBox="60 0 520 230"', 'viewBox="0 0 640 230"') : animated;
}

// The spec's link colours. Only links are paths in these colours, so they identify the arrows.
const LINK = /<path d="([^"]+)" stroke="(#a9a6a0|#E8944A)" stroke-width="([\d.]+)"[^>]*\/>/g;
// The spec's two verdict marks: a pill with a figure in it, or a small circle with a cross or tick.
// (Pictograms are drawn around 0,0 inside their node, so their circles have no cx.)
const VERDICT = /<rect [^>]*rx="14"[^>]*\/><text.*?<\/text>|<circle cx=[^>]*r="13"[^>]*\/><path [^>]*\/>/g;

function animate(svg: string, id: string): string {
  let i = 0;
  return svg
    .replace(VERDICT, '<g class="verdict">$&</g>')
    .replace(LINK, (link, d: string, colour: string, width: string) => {
      const mask = `draw-${id}-${i}`;
      // Each line is revealed through a mask that draws itself along the same route. Animating the line's own
      // dashes would be simpler, but the claim arrows already use them for their dashed pattern.
      const line = link.replace(/ marker-end="[^"]*"/, '').replace('/>', ` mask="url(#${mask})"/>`);
      const reveal = `<mask id="${mask}" maskUnits="userSpaceOnUse" x="0" y="0" width="640" height="230"><path class="reveal" d="${d}" pathLength="1" stroke="#fff" stroke-width="8" fill="none"/></mask>`;
      return `<g class="link" style="--i:${i++}">${reveal}${line}${link.includes('marker-end') ? head(d, colour, width) : ''}</g>`;
    });
}

/** One arrowhead size for every link, however thick its line (SVG markers would grow with the line). */
const HEAD = 1.75;

/** The arrowhead as its own shape, so it can wait for its line to arrive. Its tip sits where the file's marker put it. */
function head(d: string, colour: string, width: string): string {
  const [px, py, x, y] = d.match(/-?[\d.]+/g)!.map(Number).slice(-4); // the point before the end, then the end
  const angle = (Math.atan2(y - py, x - px) * 180) / Math.PI;
  return `<path class="head" d="M0 0 L8 4 L0 8 Z" fill="${colour}" transform="translate(${x} ${y}) rotate(${angle.toFixed(1)}) scale(${HEAD}) translate(${((2 * Number(width)) / HEAD - 8).toFixed(2)} -4)"/>`;
}
