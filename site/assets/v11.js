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
  menuToggle.setAttribute('aria-label', open ? 'Menüyü kapat' : 'Menüyü aç');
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

const filters = document.querySelector('.v11-filters');
if (filters) {
  const options = [...filters.querySelectorAll('[data-v11-filter]')];
  const requested = new URLSearchParams(location.search).get('kategori');
  const selection = options.some((option) => option.dataset.v11Filter === requested) ? requested : filters.dataset.v11Default;
  for (const option of options) {
    if (option.dataset.v11Filter === selection) option.setAttribute('aria-current','true');
    else option.removeAttribute('aria-current');
  }
  for (const product of document.querySelectorAll('[data-v11-category]')) {
    const category = product.dataset.v11Category;
    product.hidden = Boolean(selection && category !== selection && !category.startsWith(`${selection}-`));
  }
}

const localeSelect = document.querySelector('[data-v11-language]');
const localeNote = document.querySelector('.v11-language-note');
const supportedLocales = new Set([...localeSelect.options].map((option) => option.value));
const localPreview = ['127.0.0.1', 'localhost', '[::1]'].includes(location.hostname);
const approvedMessages = { tr: {} };
const localizedNodes = [...document.querySelectorAll('[data-i18n]')].map((node) => [node, [...node.childNodes].map((child) => child.cloneNode(true))]);

function setLocale(code) {
  const messages = approvedMessages[code];
  const preview = !messages && localPreview;
  document.documentElement.lang = messages ? code : 'tr';
  document.documentElement.dir = code === 'ar' && (messages || preview) ? 'rtl' : 'ltr';
  localeSelect.value = code;
  for (const [node, original] of localizedNodes) {
    const translated = messages?.[node.dataset.i18n];
    if (translated) node.textContent = translated;
    else if (node.lang && node.lang !== 'tr') node.replaceChildren(...original.map((child) => child.cloneNode(true)));
    node.lang = translated ? code : 'tr';
  }
  localeNote.hidden = Boolean(messages);
  localeNote.textContent = preview
    ? `${code.toUpperCase()} düzen önizlemesi · İçerik Türkçe. Onaylı çeviri bekleniyor.`
    : 'Bu dil için onaylı içerik bekleniyor. Türkçe içerik görüntüleniyor.';
}

const requestedLocale = new URLSearchParams(location.search).get('lang');
let initialLocale = 'tr';
if (localPreview) {
  try { initialLocale = sessionStorage.getItem('tril-preview-locale') || 'tr'; } catch { /* Storage may be unavailable. */ }
  if (supportedLocales.has(requestedLocale)) initialLocale = requestedLocale;
}
setLocale(supportedLocales.has(initialLocale) ? initialLocale : 'tr');
localeSelect.addEventListener('change', () => {
  setLocale(localeSelect.value);
  if (localPreview) {
    try { sessionStorage.setItem('tril-preview-locale', localeSelect.value); } catch { /* Preview still works without storage. */ }
    const url = new URL(location.href);
    if (localeSelect.value === 'tr') url.searchParams.delete('lang');
    else url.searchParams.set('lang', localeSelect.value);
    history.replaceState(null, '', url);
  }
});

if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const observer = new IntersectionObserver((entries) => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      entry.target.classList.add('v11-reveal');
      observer.unobserve(entry.target);
    }
  }, { threshold: 0.15 });
  for (const section of document.querySelectorAll('.v11-home-section')) observer.observe(section);
}
