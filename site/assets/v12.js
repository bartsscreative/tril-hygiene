const year = new Date().getFullYear();
for (const element of document.querySelectorAll('[data-current-year]')) {
  element.textContent = year;
  element.dateTime = String(year);
}

const categoryFilters = document.querySelector('.v11-filters');
if (categoryFilters) {
  const categoryOptions = [...categoryFilters.querySelectorAll('[data-v11-filter]')];
  const brandOptions = [...document.querySelectorAll('[data-v12-brand-filter]')];
  const query = new URLSearchParams(location.search);
  let requestedCategory = query.get('kategori');
  if (!brandOptions.length) {
    if (requestedCategory === 'yuzey-temizlik-havlusu') requestedCategory = 'yuzey-temizlik-havlusu-100';
    if (requestedCategory === 'islak-mendil' && !categoryOptions.some(option => option.dataset.v11Filter === 'islak-mendil-90')) {
      requestedCategory = 'islak-mendil-120';
    }
  }
  const requestedBrand = query.get('marka');
  const category = categoryOptions.some((option) => option.dataset.v11Filter === requestedCategory)
    ? requestedCategory : categoryFilters.dataset.v11Default;
  const brand = brandOptions.some((option) => option.dataset.v12BrandFilter === requestedBrand) ? requestedBrand : '';

  function updateFilters(options, key, activeValue, preserveKey, preserveValue) {
    for (const option of options) {
      if (option.dataset[key] === activeValue) option.setAttribute('aria-current', 'true');
      else option.removeAttribute('aria-current');
      if (preserveValue) {
        const url = new URL(option.href);
        url.searchParams.set(preserveKey, preserveValue);
        option.href = url;
      }
    }
  }

  updateFilters(categoryOptions, 'v11Filter', category, 'marka', brand);
  updateFilters(brandOptions, 'v12BrandFilter', brand, 'kategori', category);
  let count = 0;
  for (const product of document.querySelectorAll('[data-v11-category]')) {
    const productCategory = product.dataset.v11Category;
    const matchCategory = !category || productCategory === category || productCategory.startsWith(`${category}-`) || product.dataset.v13CategoryAlias === category;
    product.hidden = !matchCategory || Boolean(brand && product.dataset.v11Brand !== brand);
    if (!product.hidden) count += 1;
  }
  document.querySelector('.v12-no-results').hidden = count !== 0;
}

const gallery = document.querySelector('[data-v12-gallery]');
if (gallery) {
  const openButton = gallery.querySelector('[data-gallery-open]');
  const mainImage = openButton.querySelector('img');
  const thumbnails = [...gallery.querySelectorAll('[data-gallery-thumb]')];
  const dialog = gallery.querySelector('dialog');
  const zoomedImage = dialog.querySelector('img');
  const counter = dialog.querySelector('[data-gallery-counter]');
  let current = 0;

  function selectImage(index) {
    current = (index + thumbnails.length) % thumbnails.length;
    const thumbnail = thumbnails[current].querySelector('img');
    if (thumbnail.srcset) mainImage.srcset = thumbnail.srcset;
    else mainImage.removeAttribute('srcset');
    mainImage.src = thumbnail.src;
    zoomedImage.src = thumbnail.src;
    openButton.href = thumbnail.src;
    counter.textContent = `${current + 1} / ${thumbnails.length}`;
    thumbnails.forEach((button, i) => button.setAttribute('aria-pressed', String(i === current)));
  }

  for (const button of thumbnails) button.addEventListener('click', () => selectImage(Number(button.dataset.galleryThumb)));
  openButton.addEventListener('click', (event) => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    if (openButton.hasAttribute('data-gallery-original')) zoomedImage.src = openButton.href;
    else selectImage(current);
    dialog.showModal();
  });
  dialog.querySelector('[data-gallery-close]').addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', (event) => {
    if (event.target !== dialog) return;
    const box = dialog.getBoundingClientRect();
    if (event.clientX < box.left || event.clientX > box.right || event.clientY < box.top || event.clientY > box.bottom) dialog.close();
  });
  dialog.addEventListener('close', () => openButton.focus());
  for (const button of dialog.querySelectorAll('[data-gallery-step]')) {
    button.addEventListener('click', () => selectImage(current + Number(button.dataset.galleryStep)));
  }
  dialog.addEventListener('keydown', (event) => {
    if (thumbnails.length < 2 || !['ArrowLeft', 'ArrowRight'].includes(event.key)) return;
    event.preventDefault();
    const direction = document.documentElement.dir === 'rtl' ? -1 : 1;
    selectImage(current + (event.key === 'ArrowRight' ? direction : -direction));
  });
}

document.querySelector('[data-v12-print]')?.addEventListener('click', () => window.print());

const permissiveCatalog = document.querySelector('[data-catalog-brand="permissive"]');
const legacyCatalogAnchors = new Set(['#yuzey-temizlik-havlusu', '#islak-mendil-90', '#islak-mendil-120', '#toptan']);
if (permissiveCatalog && legacyCatalogAnchors.has(location.hash)) {
  const target = new URL(permissiveCatalog.href);
  const language = new URLSearchParams(location.search).get('lang');
  if (language) target.searchParams.set('lang', language);
  target.hash = location.hash;
  location.replace(target.href);
}
