/* Home navigation and responsive timeline. No dependencies or tracking. */
(() => {
  const nav = document.querySelector('.home-page > .top');
  if (!nav) return;
  const sections = [...nav.querySelectorAll('.nav-links a[href^="#"]')]
    .map(link => [link, document.getElementById(link.hash.slice(1))])
    .filter(([, section]) => section);
  let pending = false;
  function highlight() {
    pending = false;
    const sticky = getComputedStyle(nav).position === 'sticky';
    const threshold = (sticky ? Math.max(0, nav.getBoundingClientRect().bottom) : 0) + 60;
    let active = null;
    for (const [link, section] of sections) {
      if (section.getBoundingClientRect().top <= threshold) active = link;
    }
    for (const [link] of sections) {
      if (link === active) link.setAttribute('aria-current', 'location');
      else link.removeAttribute('aria-current');
    }
  }
  function requestHighlight() {
    if (!pending) { pending = true; requestAnimationFrame(highlight); }
  }
  addEventListener('scroll', requestHighlight, { passive: true });
  addEventListener('resize', requestHighlight);
  addEventListener('hashchange', requestHighlight);
  // Keep the full timeline available, with older years collapsed on initial mobile loads.
  if (matchMedia('(max-width: 600px)').matches) {
    document.querySelectorAll('.timeline-group').forEach((item, i) => { if (i > 0) item.open = false; });
  }
  highlight();
})();
