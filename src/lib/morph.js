// Page transitions: grow a card's picture into the banner of the page it opens, and back again.
// A picture needs a view-transition-name to do that, but a named picture is lifted out of the page and no longer
// moves with it. So pictures carry only data-morph="<the page they belong to>", and the one that is actually
// travelling is named for the length of the transition. Without this script every picture just slides with its page.
(() => {
  const KEY = 'morph';
  const picture = (path) => document.querySelector(`[data-morph="${CSS.escape(path)}"]`);
  const name = (path, transition) => {
    const el = path && picture(path);
    if (!el) return;
    el.style.viewTransitionName = 'morph';
    const clear = () => { el.style.viewTransitionName = ''; };
    transition.finished.then(clear, clear);
  };

  // Leaving: is one of this page's pictures making the trip? Either the card that was clicked,
  // or this page's own banner when going back to the list its "All posts" link points at.
  addEventListener('pageswap', (e) => {
    const url = e.viewTransition && e.activation?.entry?.url;
    if (!url) return sessionStorage.removeItem(KEY);
    const to = new URL(url).pathname;
    const back = document.querySelector('a.back')?.pathname;
    const path = to === back ? location.pathname : picture(to) ? to : '';
    sessionStorage.setItem(KEY, path);
    name(path, e.viewTransition);
  });

  // Arriving: name the matching picture, if the page we came from sent one.
  addEventListener('pagereveal', (e) => {
    const path = sessionStorage.getItem(KEY);
    sessionStorage.removeItem(KEY);
    if (e.viewTransition) name(path, e.viewTransition);
  });
})();
