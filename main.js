// Year
document.getElementById('y').textContent = new Date().getFullYear();

// Theme toggle (header.js applies the saved or system theme when the page opens)
const root = document.body, themeBtn = document.getElementById('themeBtn');
themeBtn.addEventListener('click', () => {
  const dark = root.classList.toggle('dark');
  try { localStorage.setItem('theme', dark ? 'dark' : 'light'); } catch (e) {}
});
