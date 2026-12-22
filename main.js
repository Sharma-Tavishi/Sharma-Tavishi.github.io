// Theme toggle (the initial theme is set by an inline script in <head>)
const root = document.documentElement;
const themeBtn = document.getElementById('themeBtn');
const syncThemeBtn = () => themeBtn.setAttribute('aria-pressed', root.classList.contains('dark'));
syncThemeBtn();
themeBtn.addEventListener('click', () => {
  const dark = root.classList.toggle('dark');
  syncThemeBtn();
  try { localStorage.setItem('theme', dark ? 'dark' : 'light'); } catch (e) {}
});

// Mobile nav
const navToggle = document.getElementById('navToggle');
const navLinks = document.getElementById('navLinks');
const setNav = (open) => {
  navLinks.classList.toggle('open', open);
  navToggle.setAttribute('aria-expanded', open);
};
navToggle.addEventListener('click', () => setNav(!navLinks.classList.contains('open')));
navLinks.querySelectorAll('a').forEach((a) => a.addEventListener('click', () => setNav(false)));
document.addEventListener('keydown', (e) => { if (e.key === 'Escape') setNav(false); });

// Highlight the nav link for the section in view
const links = Array.from(document.querySelectorAll('.navlink'));
const sections = links.map((a) => document.querySelector(a.getAttribute('href'))).filter(Boolean);
const spy = () => {
  const y = window.scrollY + 140;
  let idx = -1;
  sections.forEach((s, i) => { if (s.offsetTop <= y) idx = i; });
  links.forEach((a, i) => a.classList.toggle('active', i === idx));
};
document.addEventListener('scroll', spy, { passive: true });
spy();
