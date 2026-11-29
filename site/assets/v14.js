(() => {
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const top = document.querySelector('.v14-top');
  const updateTop = () => { top.hidden = scrollY < 400; };
  addEventListener('scroll', updateTop, { passive: true });
  addEventListener('pageshow', updateTop);
  top.addEventListener('click', () => {
    document.querySelector('.v11-header a').focus({ preventScroll: true });
    scrollTo({ top: 0, behavior: reduced.matches ? 'instant' : 'smooth' });
  });

  if ('IntersectionObserver' in window && !reduced.matches) {
    const observer = new IntersectionObserver(entries => {
      for (const { isIntersecting, target } of entries) {
        if (!isIntersecting) continue;
        target.classList.add('v14-visible');
        observer.unobserve(target);
      }
    }, { rootMargin: '0px 0px 20px 0px' });
    const targets = document.querySelectorAll('.v11-advantages > div,.v11-category,.v11-product,.v12-brand-copy,.v11-detail-grid > div,.v12-detail-copy dl,.v12-catalog-card,.v12-contact > *, .v12-about > *, .v11-offer');
    targets.forEach((element, index) => {
      if (element.getBoundingClientRect().top < innerHeight) return;
      element.style.setProperty('--v14-delay', `${index % 3 * 45}ms`);
      element.classList.add('v14-reveal');
      observer.observe(element);
    });
  }

  const slider = document.querySelector('[data-slider]');
  if (!slider) return;
  const header = document.querySelector('.v11-header');
  const setHeaderHeight = () => slider.style.setProperty('--v14-header', `${header.offsetHeight}px`);
  setHeaderHeight();
  if ('ResizeObserver' in window) new ResizeObserver(setHeaderHeight).observe(header);

  const slides = [...slider.querySelectorAll('.v14-slide')];
  const controls = slider.querySelector('.v14-controls');
  const dots = [...controls.querySelectorAll('[data-scene]')];
  const pause = controls.querySelector('[data-pause]');
  const status = controls.querySelector('[data-slide-status]');
  const progress = controls.querySelector('.v14-progress i');
  const duration = 6000;
  let active = 0;
  let manuallyPaused = false;
  let elapsed = 0;
  let started = 0;
  let timer;
  let preload;
  let progressMotion;
  let gesture;
  const blocked = () => reduced.matches || manuallyPaused || document.hidden || slider.contains(document.activeElement);

  function stop() {
    clearTimeout(timer);
    clearTimeout(preload);
    if (started) elapsed = Math.min(duration, elapsed + performance.now() - started);
    started = 0;
    progressMotion?.pause();
  }

  function sync() {
    slider.toggleAttribute('data-still', blocked());
    if (blocked()) { stop(); return; }
    if (started) return;
    started = performance.now();
    if (!progressMotion) {
      progressMotion = progress.animate([{ transform: 'scaleX(0)' }, { transform: 'scaleX(1)' }], { duration, fill: 'forwards' });
    }
    progressMotion.currentTime = elapsed;
    progressMotion.play();
    timer = setTimeout(() => show(active + 1), duration - elapsed);
    preload = setTimeout(() => loadScene((active + 1) % slides.length), 1200);
  }

  function loadScene(index) {
    for (const image of slides[index].querySelectorAll('img[data-src]')) {
      image.srcset = image.dataset.srcset;
      image.src = image.dataset.src;
      delete image.dataset.srcset;
      delete image.dataset.src;
    }
  }

  function show(index, announce = false) {
    stop();
    elapsed = 0;
    progressMotion?.cancel();
    progressMotion = null;
    active = (index + slides.length) % slides.length;
    loadScene(active);
    if (slider.querySelector('.v14-slide:focus-within') && !slides[active].contains(document.activeElement)) dots[active].focus();
    slides.forEach((slide, position) => {
      slide.toggleAttribute('data-active', position === active);
      slide.inert = position !== active;
      slide.setAttribute('aria-hidden', String(position !== active));
      if (position === active) dots[position].setAttribute('aria-current', 'true');
      else dots[position].removeAttribute('aria-current');
    });
    if (announce) status.textContent = dots[active].getAttribute('aria-label');
    sync();
  }

  const move = direction => show(active + direction, true);
  controls.querySelector('[data-prev]').addEventListener('click', () => move(-1));
  controls.querySelector('[data-next]').addEventListener('click', () => move(1));
  dots.forEach((dot, index) => dot.addEventListener('click', () => show(index, true)));
  pause.addEventListener('click', () => {
    manuallyPaused = !manuallyPaused;
    pause.firstElementChild.hidden = manuallyPaused;
    pause.lastElementChild.hidden = !manuallyPaused;
    pause.setAttribute('aria-pressed', String(manuallyPaused));
    sync();
  });
  slider.addEventListener('focusin', sync);
  slider.addEventListener('focusout', () => queueMicrotask(sync));
  const nextDirection = () => document.dir === 'rtl' ? -1 : 1;
  slider.addEventListener('keydown', event => {
    if (!['ArrowLeft','ArrowRight','Home','End'].includes(event.key)) return;
    event.preventDefault();
    if (event.key === 'Home' || event.key === 'End') show(event.key === 'Home' ? 0 : slides.length - 1, true);
    else move((event.key === 'ArrowRight' ? 1 : -1) * nextDirection());
  });
  slider.addEventListener('touchstart', event => {
    gesture = event.touches.length === 1 ? [event.touches[0].clientX, event.touches[0].clientY] : null;
  }, { passive: true });
  slider.addEventListener('touchcancel', () => { gesture = null; }, { passive: true });
  slider.addEventListener('touchend', event => {
    if (!gesture) return;
    const dx = event.changedTouches[0].clientX - gesture[0];
    const dy = event.changedTouches[0].clientY - gesture[1];
    if (Math.abs(dx) > 48 && Math.abs(dx) > 1.4 * Math.abs(dy)) move((dx < 0 ? 1 : -1) * nextDirection());
    gesture = null;
  }, { passive: true });
  document.addEventListener('visibilitychange', sync);
  document.querySelector('[data-v11-language]').addEventListener('change', () => {
    if (status.textContent) status.textContent = dots[active].getAttribute('aria-label');
  });
  addEventListener('pagehide', stop);
  addEventListener('pageshow', sync);
  const motionChange = () => { pause.hidden = reduced.matches; sync(); };
  reduced.addEventListener('change', motionChange);
  controls.hidden = false;
  slider.dataset.ready = '';
  motionChange();
})();
