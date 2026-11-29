const menuButton = document.querySelector('header button[aria-haspopup="dialog"]');
const desktopNav = document.querySelector('header nav');
const demoMessage = 'Demo modunda iletişim ve yönetim işlemleri kapalı.';
const status = document.createElement('p');
status.className = 'demo-status';
status.setAttribute('role', 'status');
status.hidden = true;
document.body.append(status);

let statusTimer;
function showDemoStatus() {
  clearTimeout(statusTimer);
  status.hidden = false;
  status.textContent = window.tirilText?.(demoMessage) ?? demoMessage;
  statusTimer = setTimeout(() => { status.hidden = true; }, 3600);
}

document.addEventListener('click', (event) => {
  if (event.target.closest('[data-demo-disabled], [data-demo-submit]')) {
    event.preventDefault();
    showDemoStatus();
  }
});

document.addEventListener('keydown', (event) => {
  if (event.key === 'Enter' && event.target.matches('[data-demo-disabled]')) {
    event.preventDefault();
    showDemoStatus();
  }
});

document.addEventListener('submit', (event) => {
  event.preventDefault();
  showDemoStatus();
});

if (menuButton && desktopNav) {
  const dialog = document.createElement('dialog');
  dialog.id = 'demo-mobile-menu';
  dialog.className = 'demo-menu border-border/80 bg-surface/95 text-foreground backdrop-blur-xl';
  dialog.setAttribute('aria-label', 'Menü');
  menuButton.setAttribute('aria-controls', dialog.id);

  const close = document.createElement('button');
  close.type = 'button';
  close.className = 'demo-menu-close rounded-sm opacity-70 hover:opacity-100';
  close.setAttribute('aria-label', 'Menüyü kapat');
  close.textContent = '×';
  close.addEventListener('click', () => dialog.close());

  const content = document.createElement('div');
  content.className = 'mt-10 flex flex-col gap-6 px-4';
  const nav = desktopNav.cloneNode(true);
  nav.className = 'flex flex-col gap-1';
  for (const link of nav.querySelectorAll('a')) {
    link.className = 'rounded-xl px-4 py-3.5 text-base font-medium transition-colors hover:bg-secondary';
    if (link.hasAttribute('aria-current')) link.classList.add('bg-secondary', 'text-primary');
  }
  content.append(nav);

  const contacts = document.createElement('div');
  contacts.className = 'flex flex-col gap-2';
  const actions = [
    ['header a[aria-label]', ' WhatsApp\'tan yazın', 'bg-whatsapp text-whatsapp-foreground shadow-md shadow-whatsapp/20'],
    ['header a.sm\\:inline-flex', ' Hemen Ara', 'border border-border bg-background hover:bg-secondary'],
  ];
  for (const [selector, label, classes] of actions) {
    const source = [...document.querySelectorAll(selector)].find((element) => element.hasAttribute('data-demo-disabled'));
    if (!source) continue;
    const action = source.cloneNode(true);
    action.className = `flex items-center justify-center gap-2 rounded-xl px-4 py-3.5 font-semibold transition-colors ${classes}`;
    action.removeAttribute('aria-label');
    action.replaceChildren(source.querySelector('svg').cloneNode(true), label);
    action.querySelector('svg').setAttribute('class', 'size-5');
    contacts.append(action);
  }
  content.append(contacts);

  const info = document.createElement('div');
  info.className = 'rounded-2xl border border-border/70 bg-background/60 p-4 text-xs text-muted-foreground';
  const business = document.querySelector('meta[name="author"]').content;
  const address = document.querySelector('header .truncate').textContent;
  const phone = document.querySelector('header [data-demo-disabled]').textContent;
  for (const [value, classes] of [[business, 'font-medium text-foreground'], [address, 'mt-1'], [phone, 'mt-1']]) {
    const line = document.createElement('p');
    line.className = classes;
    line.textContent = value;
    info.append(line);
  }
  content.append(info);
  dialog.append(close, content);
  document.body.append(dialog);

  menuButton.addEventListener('click', () => {
    dialog.showModal();
    menuButton.setAttribute('aria-expanded', 'true');
    menuButton.dataset.state = 'open';
  });
  dialog.addEventListener('click', (event) => {
    if (event.target !== dialog) return;
    if (event.clientX < dialog.getBoundingClientRect().left) dialog.close();
  });
  dialog.addEventListener('close', () => {
    menuButton.setAttribute('aria-expanded', 'false');
    menuButton.dataset.state = 'closed';
  });
  matchMedia('(min-width: 1024px)').addEventListener('change', (event) => {
    if (event.matches && dialog.open) dialog.close();
  });
}

const productFilters = [...document.querySelectorAll('[data-demo-filter]')];
if (productFilters.length) {
  const filter = new URLSearchParams(location.search).get('kategori') || '';
  const selected = productFilters.find((link) => link.dataset.demoFilter === filter);
  if (filter && selected) {
    for (const link of productFilters) {
      link.classList.toggle('demo-filter-active', link === selected);
      if (!link.dataset.demoFilter) link.classList.remove('bg-primary', 'text-primary-foreground', 'border-primary');
      link.setAttribute('aria-pressed', String(link === selected));
    }
    for (const product of document.querySelectorAll('[data-demo-category]')) {
      product.hidden = product.dataset.demoCategory !== filter;
    }
  }
}

document.querySelector('main button[title^="Kataloğu yazdır"]')?.addEventListener('click', () => window.print());

const progress = document.querySelector('.bg-gradient-vivid.origin-left');
if (progress) {
  const updateProgress = () => {
    const range = document.documentElement.scrollHeight - innerHeight;
    progress.style.transform = `scaleX(${range > 0 ? Math.min(1, scrollY / range) : 0})`;
  };
  window.addEventListener('scroll', updateProgress, { passive: true });
  window.addEventListener('resize', updateProgress);
  updateProgress();
}
