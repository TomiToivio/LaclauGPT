const main = document.querySelector('main');
const slides = [...main.querySelectorAll('img')];
const get = id => document.getElementById(id);
let index = 0;

function show(n, grid = false) {
  index = Math.max(0, Math.min(n, slides.length - 1));
  main.classList.toggle('grid', grid);
  slides.forEach((img, i) => {
    img.hidden = !grid && i !== index;
    if (i === index) img.setAttribute('aria-current', 'true');
    else img.removeAttribute('aria-current');
    if (grid) {
      img.tabIndex = 0;
      img.setAttribute('role', 'button');
    } else {
      img.removeAttribute('tabindex');
      img.removeAttribute('role');
    }
    if (Math.abs(i - index) <= 1) img.loading = 'eager';
  });
  document.querySelector('output').value = (index + 1) + ' / ' + slides.length;
  get('prev').disabled = index === 0;
  get('next').disabled = index === slides.length - 1;
  get('all').setAttribute('aria-pressed', String(grid));
  if (grid) slides[index].scrollIntoView({block:'nearest'});
  else main.scrollTop = 0;
  const hash = '#' + slides[index].id;
  if (location.hash !== hash) history.replaceState(null, '', hash);
}
function readHash() {
  show(slides.findIndex(img => '#' + img.id === location.hash));
}
get('prev').onclick = () => show(index - 1);
get('next').onclick = () => show(index + 1);
get('all').onclick = () => show(index, !main.classList.contains('grid'));
const full = get('full');
full.hidden = !document.fullscreenEnabled;
full.onclick = () => document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen();
document.onfullscreenchange = () => {
  full.textContent = document.fullscreenElement ? 'Exit fullscreen' : 'Fullscreen';
};
slides.forEach((img, i) => {
  img.onclick = () => {
    if (main.classList.contains('grid')) {
      show(i);
      get('all').focus();
    }
  };
});
document.addEventListener('keydown', e => {
  if (e.altKey || e.ctrlKey || e.metaKey) return;
  if (['Enter',' '].includes(e.key) && e.target.matches('[role=button]')) {
    e.preventDefault();
    e.target.click();
    return;
  }
  if (e.key === ' ' && e.target.closest('button,a')) return;
  const destinations = {ArrowRight:index+1, PageDown:index+1, ' ':index+1,
    ArrowLeft:index-1, PageUp:index-1, Home:0, End:slides.length-1, Escape:index};
  if (Object.hasOwn(destinations, e.key)) {
    e.preventDefault();
    show(destinations[e.key]);
  }
});
let start;
main.addEventListener('touchstart', e => {
  start = e.touches.length === 1 ? e.touches[0] : null;
});
main.addEventListener('touchend', e => {
  if (!start || main.classList.contains('grid') || window.visualViewport?.scale > 1) return;
  const dx = e.changedTouches[0].clientX - start.clientX;
  const dy = e.changedTouches[0].clientY - start.clientY;
  if (Math.abs(dx) > Math.max(50, Math.abs(dy)*1.5)) show(index - Math.sign(dx));
  start = null;
});
window.addEventListener('hashchange', readHash);
window.addEventListener('beforeprint', () => slides.forEach(img => img.loading = 'eager'));
document.body.classList.add('viewer');
document.querySelector('nav').hidden = false;
readHash();
