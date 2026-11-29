const navigation = document.querySelector('#site-navigation');
const menuToggle = document.querySelector('.v11-menu-toggle');
const brandContainer = document.querySelector('[data-v11-brands]');
const brandToggle = brandContainer.querySelector('button');
const brandLinks = document.querySelector('#brand-links');
const compact = matchMedia('(max-width: 950px)');
const canHover = matchMedia('(hover: hover) and (pointer: fine)');
let pinned = false;

function setBrands(open, returnFocus = false) {
  brandToggle.setAttribute('aria-expanded', String(open));
  brandLinks.hidden = !open;
  if (!open) pinned = false;
  if (returnFocus) brandToggle.focus();
}

function setMenu(open) {
  navigation.toggleAttribute('data-open', open);
  menuToggle.setAttribute('aria-expanded', String(open));
  menuToggle.setAttribute('aria-label', window.tirilText?.(open ? 'Menüyü kapat' : 'Menüyü aç') ?? (open ? 'Menüyü kapat' : 'Menüyü aç'));
  if (!open) setBrands(false);
}

menuToggle.addEventListener('click', () => setMenu(!navigation.hasAttribute('data-open')));
brandToggle.addEventListener('click', () => {
  if (pinned || (compact.matches && !brandLinks.hidden)) {
    setBrands(false);
  } else {
    pinned = true;
    setBrands(true);
  }
});

brandContainer.addEventListener('pointerenter', () => {
  if (!compact.matches && canHover.matches) setBrands(true);
});
brandContainer.addEventListener('pointerleave', () => {
  if (!compact.matches && !pinned && !brandLinks.contains(document.activeElement)) setBrands(false);
});
brandContainer.addEventListener('focusout', (event) => {
  if (!brandContainer.contains(event.relatedTarget)) setBrands(false);
});
brandToggle.addEventListener('keydown', (event) => {
  if (event.key !== 'ArrowDown') return;
  event.preventDefault();
  setBrands(true);
  brandLinks.querySelector('a').focus();
});
document.addEventListener('keydown', (event) => {
  if (event.key !== 'Escape') return;
  if (!brandLinks.hidden) {
    setBrands(false, brandContainer.contains(document.activeElement));
  } else if (compact.matches && navigation.hasAttribute('data-open')) {
    setMenu(false);
    menuToggle.focus();
  }
});
document.addEventListener('click', (event) => {
  if (!brandContainer.contains(event.target) && !brandLinks.hidden) setBrands(false);
  if (compact.matches && !event.target.closest('.v11-header')) setMenu(false);
});
compact.addEventListener('change', () => setMenu(false));

if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const observer = new IntersectionObserver((entries) => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      entry.target.classList.add('v11-reveal');
      observer.unobserve(entry.target);
    }
  }, { threshold: 0.15 });
  for (const section of document.querySelectorAll('.v11-home-section, .v12-related, .v12-about > section')) observer.observe(section);
}
