/* On narrow screens use a fixed link row, not negative-offset sticky positioning.
   Keeping its 44px grid track in flow prevents layout shifts. */
(() => {
  const header = document.querySelector('body > .top');
  const links = header?.querySelector('.nav-links');
  if (!header || !links) return;
  const narrow = window.matchMedia('(max-width: 900px)');
  const fixedClass = 'mobile-nav-fixed';
  let pending = false;
  function sync() {
    pending = false;
    // The mobile grid's first track plus top padding is 51 CSS pixels.
    // A fixed row avoids Safari's sticky/overflow edge cases.
    const pin = narrow.matches && Math.max(0, window.scrollY) >= 51;
    header.classList.toggle(fixedClass, pin);
  }
  function schedule() {
    if (!pending) {
      pending = true;
      requestAnimationFrame(sync);
    }
  }
  header.classList.add('nav-ready');
  window.addEventListener('scroll', schedule, { passive: true });
  window.addEventListener('resize', sync, { passive: true });
  window.addEventListener('pageshow', sync);
  window.addEventListener('hashchange', schedule);
  sync();
})();
