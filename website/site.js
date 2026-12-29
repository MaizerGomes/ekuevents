// Hero slider: buttons, arrow keys, swipe (native scroll) and a gentle autoplay that stops once someone interacts.
{
  const box = document.querySelector('.slider');
  if (box) {
    const track = box.querySelector('.slides');
    const slides = [...track.children];
    const dots = [...box.querySelectorAll('.dot')];
    let i = 0, timer = null;
    const mark = () => dots.forEach((d, k) => d.setAttribute('aria-current', k === i ? 'true' : 'false'));
    const go = n => { i = (n + slides.length) % slides.length; track.scrollTo({ left: i * track.clientWidth }); mark(); };
    const stop = () => { clearInterval(timer); timer = null; };
    dots.forEach(d => d.addEventListener('click', () => { stop(); go(+d.dataset.i); }));
    box.querySelector('.prev').addEventListener('click', () => { stop(); go(i - 1); });
    box.querySelector('.next').addEventListener('click', () => { stop(); go(i + 1); });
    track.addEventListener('keydown', e => {
      if (e.key === 'ArrowRight') { e.preventDefault(); stop(); go(i + 1); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); stop(); go(i - 1); }
    });
    track.addEventListener('scroll', () => {
      const n = Math.round(track.scrollLeft / track.clientWidth);
      if (n !== i && n >= 0 && n < slides.length) { i = n; mark(); }
    }, { passive: true });
    track.addEventListener('pointerdown', stop);
    track.addEventListener('wheel', stop, { passive: true });
    if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
      timer = setInterval(() => go(i + 1), 6000);
      box.addEventListener('mouseenter', () => clearInterval(timer));
      box.addEventListener('mouseleave', () => { if (timer) timer = setInterval(() => go(i + 1), 6000); });
    }
  }
}
