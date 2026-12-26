// Portuguese is in the markup; English comes from data-en. The choice is kept across pages.
const nodes = [...document.querySelectorAll('[data-en]')];
nodes.forEach(n => n.dataset.pt = n.textContent);
const button = document.getElementById('lang');
function show(to) {
  document.documentElement.lang = to;
  nodes.forEach(n => n.textContent = n.dataset[to]);
  button.textContent = to === 'pt' ? 'English' : 'Português';
}
button.onclick = () => {
  const to = document.documentElement.lang === 'pt' ? 'en' : 'pt';
  localStorage.setItem('lang', to);
  show(to);
};
if (localStorage.getItem('lang') === 'en') show('en');
