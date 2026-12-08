/* =====================================================================
   Gladko drsenje (smooth scroll) — brez zunanjih knjižnic.
   • Kolešček miške / sledilna ploščica: stran drsi z mehkim pojemkom.
   • Dotik (telefon, tablica): ostane naravno drsenje brskalnika.
   • Tipkovnica, drsnik in povezave (#sidra) delujejo kot prej;
     sidra drsijo gladko in upoštevajo višino menija.
   • Če ima uporabnik vklopljeno »zmanjšano gibanje«, se ne vklopi.
   ===================================================================== */
(function () {
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var coarse = window.matchMedia && matchMedia('(pointer: coarse)').matches;
  if (reduce || coarse) return;

  var root = document.documentElement;
  root.style.scrollBehavior = 'auto';          // we animate ourselves; CSS smooth would fight every frame
  window.__smoothScroll = true;

  var target = scrollY, cur = scrollY, raf = 0, last = 0;
  var EASE = 0.09;                             // fraction of the remaining distance per 60 Hz frame
  function maxY() { return root.scrollHeight - innerHeight; }
  function clampY(y) { return Math.max(0, Math.min(maxY(), y)); }

  function step(now) {
    var dt = last ? Math.min(64, now - last) : 16.7; last = now;
    var k = 1 - Math.pow(1 - EASE, dt / 16.7);  // frame-rate independent
    cur += (target - cur) * k;
    if (Math.abs(target - cur) < 0.4) cur = target;
    scrollTo(0, cur);
    if (cur !== target) raf = requestAnimationFrame(step); else { raf = 0; last = 0; }
  }
  function go(y) { target = clampY(y); if (!raf) { cur = scrollY; raf = requestAnimationFrame(step); } }

  /* let elements that can scroll themselves (open menus, dialogs, text areas) keep the wheel */
  function scrollsItself(el, dy) {
    for (; el && el !== document.body && el !== root; el = el.parentElement) {
      var cs = getComputedStyle(el), oy = cs.overflowY;
      if ((oy === 'auto' || oy === 'scroll') && el.scrollHeight > el.clientHeight + 1) {
        if ((dy < 0 && el.scrollTop > 0) || (dy > 0 && el.scrollTop + el.clientHeight < el.scrollHeight - 1)) return true;
      }
    }
    return false;
  }

  addEventListener('wheel', function (e) {
    if (e.ctrlKey || e.defaultPrevented) return;                 // pinch-zoom / handled elsewhere
    if (Math.abs(e.deltaX) > Math.abs(e.deltaY)) return;          // horizontal gestures stay native
    if (document.body.style.overflow === 'hidden') return;        // a dialog has locked the page
    var dy = e.deltaY * (e.deltaMode === 1 ? 40 : e.deltaMode === 2 ? innerHeight : 1);
    if (scrollsItself(e.target, dy)) return;
    e.preventDefault();
    go((raf ? target : scrollY) + dy);
  }, { passive: false });

  /* keyboard, scrollbar drags and programmatic jumps: adopt the new position */
  addEventListener('scroll', function () { if (!raf) target = cur = scrollY; }, { passive: true });
  addEventListener('resize', function () { target = clampY(target); });

  /* in-page links glide too, stopping just below the fixed menu */
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="#"]');
    if (!a || a.getAttribute('href').length < 2) return;
    var el = document.querySelector(a.getAttribute('href'));
    if (!el) return;
    e.preventDefault();
    var nav = document.querySelector('header'), off = nav ? nav.offsetHeight : 0;
    go(el.getBoundingClientRect().top + scrollY - off);
    history.pushState(null, '', a.getAttribute('href'));
  });
})();
