// Hand-drawn card images for blog posts: src/assets/cards/<post id>.svg (see the blog card spec).
// Returned as raw SVG so pages inline them and they pick up the site font.
const cards = import.meta.glob<string>('../assets/cards/*.svg', { query: '?raw', import: 'default', eager: true });

/** The post's drawn card, or undefined. `wide` shows the full 640-unit drawing (for the post banner) instead of the card crop. */
export function cardSvg(postId: string, { wide = false } = {}): string | undefined {
  const svg = cards[`../assets/cards/${postId}.svg`];
  return svg && wide ? svg.replace('viewBox="60 0 520 230"', 'viewBox="0 0 640 230"') : svg;
}
