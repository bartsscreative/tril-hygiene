const { chromium } = require(process.env.TIRIL_PLAYWRIGHT || 'playwright');
const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const path = require('node:path');

const base = process.env.TIRIL_PREVIEW || 'http://127.0.0.1:4179/tril-hygiene/';
const out = process.env.TIRIL_QA_OUT || 'qa/v1.4';
const langs = ['tr', 'en', 'ar', 'de', 'ru', 'es'];
const sizes = [[3840,2160],[2560,1440],[1920,1080],[1440,900],[1366,768],[1024,768],[768,1024],[390,844],[360,800]];
const localizedNav = ['Anasayfa', 'Home', 'الرئيسية', 'Startseite', 'Главная', 'Inicio'];
const routes = async () => (await fs.readdir('site', { recursive: true })).map(x => x.replaceAll('\\', '/')).filter(x => x.endsWith('index.html')).map(x => x.replace(/index\.html$/, '')).sort();

async function main() {
  const browser = await chromium.launch({ executablePath: process.env.TIRIL_CHROME, headless: true });
  try {
    await fs.mkdir(out, { recursive: true });
    const page = await browser.newPage({ reducedMotion: 'reduce' });
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    page.on('console', entry => { if (entry.type() === 'error') errors.push(`${entry.location().url} ${entry.text()}`); });
    const paths = await routes();
    const results = [];
    const functionalOnly = process.argv.includes('--functional-only');
    const captureOnly = process.argv.includes('--capture-only');
    const fullMatrix = !functionalOnly && !captureOnly;
    for (const [index, lang] of (fullMatrix ? langs : []).entries()) {
      for (const route of paths) {
        await page.goto(`${base}${route}?lang=${lang}`);
        await page.evaluate(() => document.fonts.ready);
        assert.equal(await page.locator('html').getAttribute('lang'), lang);
        assert.equal(await page.locator('html').getAttribute('dir'), lang === 'ar' ? 'rtl' : 'ltr', JSON.stringify({ route, errors }));
        assert.equal(await page.locator('#site-navigation > a').first().textContent(), localizedNav[index]);
        const heading = await page.locator('main h1').first().innerText();
        assert.ok(heading.trim());
        const measurements = [];
        for (const [width, height] of sizes) {
          await page.setViewportSize({ width, height });
          const delta = await page.evaluate(async () => {
            await document.fonts.ready;
            await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
            return document.documentElement.scrollWidth - document.documentElement.clientWidth;
          });
          measurements.push({ width, height, overflow: delta });
        }
        results.push({ lang, route, heading, measurements });
      }
      console.log(`Checked ${lang}: ${paths.length} routes × ${sizes.length} sizes`);
    }
    if (fullMatrix) await fs.writeFile(path.join(out, 'browser-matrix.json'), JSON.stringify({ results, errors }, null, 2));

    const tests = [];
    const verify = async (name, callback) => {
      if (captureOnly) return;
      try { await callback(); tests.push({ name, pass: true }); }
      catch (error) { tests.push({ name, pass: false, error: error.message }); }
    };
    const count = () => page.locator('main article[data-product]:visible').count();
    await verify('Brand filters and category intersections', async () => {
      await page.goto(`${base}markalar/tiril/?lang=tr`);
      for (const [brand, filters] of [['tiril', [['',5],['islak-mendil-120',3],['yuzey-temizlik-havlusu-100',2]]],
        ['permissive', [['',9],['islak-mendil-90',3],['islak-mendil-120',3],['yuzey-temizlik-havlusu-100',3]]]]) {
        await page.goto(`${base}markalar/${brand}/?lang=en`);
        assert.equal(await page.locator('[data-v11-filter]').count(),filters.length);
        for (const [key, expected] of filters) {
          await page.locator(`[data-v11-filter="${key}"]`).click();
          await page.locator(`[aria-current="true"][data-v11-filter="${key}"]`).waitFor();
          assert.equal(await count(), expected);
          assert.ok(await page.locator('.v12-no-results').isHidden());
        }
      }
      for (const [brand, expected] of [['tiril', 2], ['permissive', 3]]) {
        await page.goto(`${base}kategoriler/yuzey-temizlik-havlusu/?lang=tr&marka=${brand}`);
        assert.equal(await count(), expected);
      }
      await page.goto(`${base}kategoriler/islak-mendil/?lang=es&marka=tiril&kategori=islak-mendil-90`);
      assert.equal(await count(), 0);
      assert.equal(await page.locator('.v12-no-results').innerText(), 'No hay productos para esta marca y categoría.');
    });
    await verify('All 14 galleries and two original PNG lightboxes', async () => {
      for (const route of paths.filter(x => /^urunler\/[^/]+\/$/.test(x))) {
        await page.goto(`${base}${route}?lang=tr`);
        const thumb = page.locator('[data-gallery-thumb="1"]');
        if (await thumb.count()) await thumb.click();
        const trigger = page.locator('[data-gallery-open]');
        const optimized = await trigger.getAttribute('data-gallery-original') !== null;
        if (optimized) {
          assert.match(await trigger.locator('img').evaluate(i => i.currentSrc), /\.webp$/);
          assert.equal(await trigger.locator('img').evaluate(i => getComputedStyle(i).objectFit), 'contain');
        }
        await trigger.click();
        const dialog = page.locator('dialog[open]');
        if (optimized) assert.match(await dialog.locator('img').getAttribute('src'), /\.png$/);
        if (await thumb.count()) await dialog.locator('[data-gallery-close]').press('ArrowRight');
        await page.keyboard.press('Escape');
        await dialog.waitFor({ state: 'hidden' });
      }
    });
    await verify('Language navigation, reload, back and forward', async () => {
      await page.setViewportSize({ width: 1440, height: 900 });
      await page.goto(`${base}?lang=tr`);
      await page.locator('[data-v11-language]').selectOption('ar');
      assert.equal(await page.locator('html').getAttribute('dir'), 'rtl');
      await page.reload();
      assert.equal(await page.locator('html').getAttribute('lang'), 'ar');
      await page.locator('[data-v11-brands] button').press('ArrowDown');
      await page.locator('#brand-links a').first().click();
      assert.match(page.url(), /markalar\/tiril\/\?lang=ar$/);
      await page.locator('html[lang="ar"][dir="rtl"]').waitFor();
      // Chrome can skip history entries added without a trusted interaction.
      await page.locator('main h1').click();
      await page.locator('[data-v11-language]').selectOption('de');
      await page.waitForURL(/lang=de/);
      await page.goBack();
      assert.equal(await page.locator('html').getAttribute('lang'), 'ar');
      await page.goForward();
      await page.locator('html[lang="de"][dir="ltr"]').waitFor();
      assert.equal(await page.locator('html').getAttribute('dir'), 'ltr');
      await page.setViewportSize({ width: 390, height: 844 });
      await page.locator('.v11-menu-toggle').click();
      await page.locator('[data-v11-brands] button').click();
      assert.ok(await page.locator('#brand-links').isVisible());
    });
    await verify('Catalog and secure demo form', async () => {
      await page.goto(`${base}e-katalog/?lang=en#islak-mendil-90`);
      await page.waitForURL(/markalar\/permissive\/e-katalog\/\?lang=en#islak-mendil-90/);
      await page.goto(`${base}markalar/tiril/e-katalog/?lang=en`);
      assert.equal(await count(), 5);
      await page.goto(`${base}iletisim/?lang=en`);
      assert.equal(await page.locator('fieldset[disabled] :is(input,textarea,select)').count(), 7);
      await page.locator('form button').click();
      assert.match(await page.locator('.demo-status').innerText(), /disabled/);
    });
    await require('./qa_motion_v14.cjs')({browser, base, verify, errors, out});
    if (!captureOnly) await fs.writeFile(path.join(out, 'functional.json'), JSON.stringify({ tests, errors }, null, 2));
    console.log(tests, errors);
    if (tests.some(test => !test.pass) || errors.length || results.some(result => result.measurements.some(m => m.overflow))) process.exitCode = 1;
    if (functionalOnly) return;

    const capture = async (name, route, lang, width, height, action) => {
      await page.setViewportSize({ width, height });
      await page.goto(`${base}${route}${route.includes('?') ? '&' : '?'}lang=${lang}`);
      if (action) await action();
      await page.evaluate(async () => {
        await document.fonts.ready;
        await Promise.all([...document.images].filter(img => img.getAttribute('src') && img.getBoundingClientRect().top < innerHeight && img.getBoundingClientRect().height).map(img => img.decode().catch(() => {})));
      });
      await page.screenshot({ path: path.join(out, `${name}.jpg`), type: 'jpeg', quality: 90, animations: 'disabled' });
    };
    for (const [width,height] of sizes) await capture(`home-${width}x${height}`,'','tr',width,height);
    await page.emulateMedia({ reducedMotion:'no-preference' });
    for (let i=0;i<4;i++) await capture(`hero-${i+1}`,'','tr',1440,900,() => page.locator(`[data-scene="${i}"]`).click());
    await page.emulateMedia({ reducedMotion:'reduce' });
    await capture('tiril','markalar/tiril/','tr',1440,900);
    await capture('permissive','markalar/permissive/','tr',1440,900);
    await capture('product','urunler/tiril-fresh-surface-cleaning-100/','tr',1440,900);
    await capture('filter-tiril','markalar/tiril/?kategori=yuzey-temizlik-havlusu-100','tr',1440,900,() => page.locator('.v11-filters').scrollIntoViewIfNeeded());
    await capture('filter-permissive','markalar/permissive/?kategori=islak-mendil-90','tr',1440,900,() => page.locator('.v11-filters').scrollIntoViewIfNeeded());
    await capture('back-to-top','','tr',390,844,async () => {
      await page.evaluate(() => scrollTo(0, 650));
      await page.locator('.v14-top').waitFor();
    });
    await capture('home-arabic','','ar',1440,900);
    await capture('mobile-arabic','','ar',390,844);
  } finally { await browser.close(); }
}

main().catch(error => { console.error(error); process.exitCode = 1; });
