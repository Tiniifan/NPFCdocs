// Loaded in <head> so the page is painted with the right theme from the start.

function readSetting(name) {
  try { return localStorage.getItem('npfc-' + name); } catch (e) { return null; }
}

function saveSetting(name, value) {
  try { localStorage.setItem('npfc-' + name, value); } catch (e) { /* private browsing */ }
}

document.documentElement.dataset.theme =
  readSetting('theme') || (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
