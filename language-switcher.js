// Keep the current section when switching to the same document in another language.
document.querySelectorAll('.language-switcher a').forEach((link) => {
  const updateHash = () => { link.hash = window.location.hash; };
  updateHash();
  window.addEventListener('hashchange', updateHash);
});
