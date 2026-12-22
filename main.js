// Loaded in <head> so the saved theme applies before the page paints (no white flash).
(function () {
  var root = document.documentElement;
  var dark;
  try { var saved = localStorage.getItem('theme'); if (saved) dark = saved === 'dark'; } catch (e) {}
  if (dark === undefined) dark = window.matchMedia('(prefers-color-scheme: dark)').matches;
  root.classList.toggle('dark', dark);

  document.addEventListener('DOMContentLoaded', function () {
    var btn = document.getElementById('themeBtn');
    if (btn) {
      var sync = function () { btn.setAttribute('aria-pressed', root.classList.contains('dark')); };
      sync();
      btn.addEventListener('click', function () {
        var isDark = root.classList.toggle('dark');
        sync();
        try { localStorage.setItem('theme', isDark ? 'dark' : 'light'); } catch (e) {}
      });
    }

    // On narrow screens the tab row scrolls sideways: bring the current tab into view.
    var list = document.getElementById('tabList');
    var current = list && list.querySelector('[aria-current="page"]');
    if (current) list.scrollLeft = current.offsetLeft - (list.clientWidth - current.offsetWidth) / 2;
    if (list) {
      var fade = function () {
        list.classList.toggle('more-left', list.scrollLeft > 2);
        list.classList.toggle('more-right', list.scrollLeft + list.clientWidth < list.scrollWidth - 2);
      };
      fade();
      list.addEventListener('scroll', fade, { passive: true });
      window.addEventListener('resize', fade);
    }
  });
})();
