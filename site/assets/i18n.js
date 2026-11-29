(() => {
  const catalog = window.tirilLocales;
  const picker = document.querySelector('[data-v11-language]');
  const originalTitle = document.title;
  const normal = (s) => s.trim().replace(/\s+/gu, ' ');
  const sources = [];
  const walker = document.createTreeWalker(document.documentElement, NodeFilter.SHOW_TEXT);
  for (let node = walker.nextNode(); node; node = walker.nextNode()) {
    if (normal(node.data) && !node.parentElement.closest('script,style,svg,[data-v11-language],.demo-status,[data-current-year]')) {
      sources.push([node, null, node.data]);
    }
  }
  for (const node of document.querySelectorAll('[aria-label],[alt],[title],meta[name=description]')) {
    for (const attribute of ['aria-label', 'alt', 'title', 'content']) {
      if (node.hasAttribute(attribute)) sources.push([node, attribute, node.getAttribute(attribute)]);
    }
  }
  const supports = (code) => code === 'tr' || Object.hasOwn(catalog, code);
  let active = 'tr';
  window.tirilText = (text) => catalog[active]?.[normal(text)] ?? text;
  const urlLocale = () => new URLSearchParams(location.search).get('lang');

  function apply(code) {
    active = supports(code) ? code : 'tr';
    picker.value = active;
    document.documentElement.lang = active;
    document.documentElement.dir = active === 'ar' ? 'rtl' : 'ltr';
    document.querySelector('main').lang = active;
    for (const [node, attribute, original] of sources) {
      const rendered = original.replace(/\S(?:[\s\S]*\S)?/u, (value) => window.tirilText(value));
      if (attribute) node.setAttribute(attribute, rendered);
      else node.data = rendered;
    }
    if (active === 'tr') {
      document.title = originalTitle;
    } else {
      const pageHeading = document.querySelector('main h1');
      if (pageHeading) document.title = `${normal(pageHeading.innerText || pageHeading.textContent)} | TİRİL Hygiene`;
    }
    const menu = document.querySelector('.v11-menu-toggle');
    menu.setAttribute('aria-label',window.tirilText(menu.getAttribute('aria-expanded') === 'true' ? 'Menüyü kapat' : 'Menüyü aç'));
    for (const link of document.querySelectorAll('a[href]')) {
      const href = link.getAttribute('href');
      if (href.startsWith('#')) continue;
      const target = new URL(href, location.href);
      if (target.origin !== location.origin || !target.pathname.endsWith('/')) continue;
      if (active === 'tr') target.searchParams.delete('lang');
      else target.searchParams.set('lang', active);
      link.href = target;
    }
    try { sessionStorage.setItem('tiril-language', active); } catch { /* Storage is optional. */ }
  }

  let stored;
  try { stored = sessionStorage.getItem('tiril-language'); } catch { /* Direct URLs still work. */ }
  apply(urlLocale() ?? stored);
  picker.addEventListener('change', () => {
    const url = new URL(location.href);
    url.searchParams.set('lang', picker.value);
    history.pushState(null, '', url);
    apply(picker.value);
  });
  addEventListener('popstate', () => apply(urlLocale() ?? 'tr'));
})();
