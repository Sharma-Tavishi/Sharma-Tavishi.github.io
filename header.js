// The pinned header shown on every page: photo, short intro, then the page navigation.
// Edit it here once and every page updates. To add a page, add it to PAGES.
(function () {
  var PAGES = [
    ['index.html', 'About'],
    ['research.html', 'Research'],
    ['projects.html', 'Projects'],
    ['experience.html', 'Experience'],
    ['skills.html', 'Skills'],
    ['contact.html', 'Contact']
  ];

  // Apply the saved (or system) theme before the page paints, so there is no flash.
  var saved = null;
  try { saved = localStorage.getItem('theme'); } catch (e) {}
  if (saved ? saved === 'dark' : window.matchMedia('(prefers-color-scheme: dark)').matches) {
    document.body.classList.add('dark');
  }

  // Which page is this? ("/" and "/projects" both work, as well as "projects.html")
  var name = function (path) { return (path.split('/').pop() || 'index').replace(/\.html$/, ''); };
  var here = name(location.pathname);
  var links = PAGES.map(function (p) {
    var current = name(p[0]) === here ? ' aria-current="page"' : '';
    return '<a class="navlink" href="' + p[0] + '"' + current + '>' + p[1] + '</a>';
  }).join('');

  document.currentScript.insertAdjacentHTML('afterend', `
  <div class="masthead">
    <header class="wrap mast">
      <a class="mast-photo" href="index.html"><img src="Tavishi_Headshot.jpeg" alt="Tavishi Sharma" width="76" height="76" /></a>
      <div class="mast-text">
        <a class="mast-name" href="index.html">Tavishi Sharma</a>
        <p class="mast-role">MS AI Engineering @ Carnegie Mellon</p>
        <p class="mast-about">I design and study trustworthy, agentic AI systems — spanning runtime safety verification for autonomous agents and interpretable machine learning that communicates its reasoning to non-technical stakeholders.</p>
      </div>
      <div class="mast-actions">
        <a class="btn primary" href="Tavishi_Sharma_Resume.pdf" target="_blank" rel="noopener">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M14 3v5h5M8 3H6a2 2 0 00-2 2v14a2 2 0 002 2h12a2 2 0 002-2V8l-5-5H8z"/><path d="M9 13h6M9 17h4"/></svg>
          Résumé
        </a>
        <a class="icon-btn" href="mailto:tavishisharma0505@gmail.com" aria-label="Email" title="Email">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>
        </a>
        <a class="icon-btn" href="https://github.com/Sharma-Tavishi" target="_blank" rel="noopener" aria-label="GitHub" title="GitHub">
          <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2C6.48 2 2 6.58 2 12.25c0 4.53 2.87 8.37 6.84 9.73.5.1.68-.22.68-.49 0-.24-.01-.87-.01-1.71-2.78.62-3.37-1.37-3.37-1.37-.45-1.18-1.11-1.5-1.11-1.5-.91-.64.07-.63.07-.63 1 .07 1.53 1.06 1.53 1.06.89 1.56 2.34 1.11 2.91.85.09-.66.35-1.11.63-1.36-2.22-.26-4.56-1.14-4.56-5.06 0-1.12.39-2.03 1.03-2.75-.1-.26-.45-1.3.1-2.71 0 0 .84-.28 2.75 1.05a9.34 9.34 0 015 0c1.91-1.33 2.75-1.05 2.75-1.05.55 1.41.2 2.45.1 2.71.64.72 1.03 1.63 1.03 2.75 0 3.93-2.34 4.79-4.57 5.05.36.32.68.94.68 1.9 0 1.37-.01 2.47-.01 2.81 0 .27.18.6.69.49A10.02 10.02 0 0022 12.25C22 6.58 17.52 2 12 2z"/></svg>
        </a>
        <a class="icon-btn" href="https://www.linkedin.com/in/tavishi-sharma05/" target="_blank" rel="noopener" aria-label="LinkedIn" title="LinkedIn">
          <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 11-.02 5 2.5 2.5 0 01.02-5zM3 9h4v12H3zM10 9h3.8v1.7h.05c.53-1 1.83-2.06 3.77-2.06 4.03 0 4.78 2.65 4.78 6.1V21h-4v-5.4c0-1.3-.02-2.96-1.8-2.96-1.8 0-2.08 1.4-2.08 2.86V21h-4z"/></svg>
        </a>
        <button class="icon-btn" id="themeBtn" type="button" aria-label="Toggle dark mode" title="Toggle dark mode">
          <svg class="i-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M21 12.8A9 9 0 1111.2 3a7 7 0 009.8 9.8z"/></svg>
          <svg class="i-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>
        </button>
      </div>
    </header>
    <nav class="pagenav" aria-label="Pages">
      <div class="wrap pagenav-links">${links}</div>
    </nav>
  </div>`);

  // On narrow phones the links scroll sideways: show the current page and fade the edge that has more.
  var nav = document.querySelector('.pagenav-links');
  var current = nav.querySelector('[aria-current="page"]');
  var edges = function () {
    nav.classList.toggle('more-left', nav.scrollLeft > 2);
    nav.classList.toggle('more-right', nav.scrollLeft + nav.clientWidth < nav.scrollWidth - 2);
  };
  var settle = function () {
    if (current && nav.scrollWidth > nav.clientWidth) {
      nav.scrollLeft = current.offsetLeft - (nav.clientWidth - current.offsetWidth) / 2;
    }
    edges();
  };
  settle();
  window.addEventListener('load', settle);
  window.addEventListener('resize', edges);
  nav.addEventListener('scroll', edges, { passive: true });
})();
