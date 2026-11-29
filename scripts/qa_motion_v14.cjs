const assert = require('node:assert/strict');

module.exports = async ({ browser, base, verify, errors, out }) => {
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 }, reducedMotion: 'no-preference' });
  page.on('pageerror', error => errors.push(error.message));
  page.on('console', entry => { if (entry.type() === 'error') errors.push(entry.text()); });
  const go = (lang='tr') => page.goto(`${base}?lang=${lang}`);
  const active = () => page.locator('.v14-slide[data-active]').getAttribute('id');
  const expectScene = index => page.locator(`#hero-scene-${index}[data-active]`).waitFor();
  const button = name => page.locator(`[data-${name}]`);
  try {
    await verify('Four translated scenes, image dimensions and actions in six languages', async () => {
      await page.emulateMedia({ reducedMotion:'reduce' });
      const sources = new Set();
      for (const lang of ['tr','en','ar','de','ru','es']) {
        await go(lang);
        const headings = [];
        for (let i=0; i<4; i++) {
          await page.locator(`[data-scene="${i}"]`).click();
          const slide = page.locator('.v14-slide[data-active]');
          headings.push(await slide.locator('h1,h2').innerText());
          assert.equal(await page.locator(`[data-scene="${i}"]`).getAttribute('aria-label'), headings[i]);
          assert.equal(await slide.locator('.v11-actions :is(a,button)').count(), i === 0 ? 2 : 1);
          assert.deepEqual(await slide.locator('img').evaluateAll(images => images.map(i => i.hasAttribute('width') && i.hasAttribute('height'))), Array(i===1 ? 3 : i===2 ? 2 : 1).fill(true));
        }
        sources.add(headings.join('|'));
        await page.evaluate(() => scrollTo(0, 650));
        assert.ok((await page.locator('.v14-top').getAttribute('aria-label')).length > 2);
        for (const [brand, expected] of [['tiril',3],['permissive',4]]) {
          await page.goto(`${base}markalar/${brand}/?lang=${lang}`);
          assert.equal(await page.locator('[data-v11-filter]').count(),expected);
        }
      }
      assert.equal(sources.size, 6);
    });

    await verify('Autoplay, pause, keyboard focus and reduced motion', async () => {
      await page.clock.install();
      await page.emulateMedia({ reducedMotion:'no-preference' });
      await go();
      await page.clock.runFor(6100);
      assert.equal(await active(), 'hero-scene-2');
      await button('pause').click();
      await page.locator('h1').evaluate(el => { el.tabIndex = -1; });
      await page.locator('[data-pause]').evaluate(el => el.blur());
      await page.clock.runFor(6200);
      assert.equal(await active(), 'hero-scene-2');
      await button('pause').click();
      await button('next').focus();
      await page.clock.runFor(6200);
      assert.equal(await active(), 'hero-scene-2');
      await button('next').press('ArrowRight');
      assert.equal(await active(), 'hero-scene-3');
      await button('next').press('End');
      assert.equal(await active(), 'hero-scene-4');
      await button('next').press('Home');
      assert.equal(await active(), 'hero-scene-1');
      await button('next').evaluate(el => el.blur());
      await page.evaluate(() => {
        Object.defineProperty(document, 'hidden', { configurable: true, value: true });
        document.dispatchEvent(new Event('visibilitychange'));
      });
      await page.clock.runFor(6200);
      assert.equal(await active(), 'hero-scene-1');
      await page.evaluate(() => {
        delete document.hidden;
        document.dispatchEvent(new Event('visibilitychange'));
      });
      await page.clock.runFor(6200);
      assert.equal(await active(), 'hero-scene-2');
      await page.emulateMedia({ reducedMotion:'reduce' });
      await go('ar');
      await page.clock.runFor(6200);
      assert.equal(await active(), 'hero-scene-1');
      assert.ok(await button('pause').isHidden());
      await button('next').press('ArrowLeft');
      assert.equal(await active(), 'hero-scene-2');
    });

    await verify('Real touch swipe in LTR and RTL', async () => {
      const mobile = await browser.newPage({ viewport: { width:390,height:844 }, hasTouch:true, isMobile:true, reducedMotion:'reduce' });
      try {
        const cdp = await mobile.context().newCDPSession(mobile);
        for (const [lang, from, to] of [['tr', 320, 90],['ar',90,320]]) {
          await mobile.goto(`${base}?lang=${lang}`);
          await cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x:from,y:310}]});
          for (const fraction of [.25,.5,.75,1]) await cdp.send('Input.dispatchTouchEvent',{type:'touchMove',touchPoints:[{x:from+(to-from)*fraction,y:310}]});
          await cdp.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});
          await mobile.locator('#hero-scene-2[data-active]').waitFor({timeout:5000});
        }
      } finally { await mobile.close(); }
    });

    await verify('Motion, page transition, scroll reveal and back-to-top', async () => {
      const motion = await browser.newPage({ viewport: { width:1440,height:900 }, reducedMotion:'no-preference' });
      try {
        await motion.goto(base);
        const quote = motion.locator('[data-active] .v11-actions .v11-button').first();
        await quote.hover();
        assert.equal(await quote.evaluate(e => getComputedStyle(e).transitionDuration.includes('0.18s')), true);
        await motion.waitForFunction(() => getComputedStyle(document.querySelector('[data-active] .v11-actions .v11-button')).translate === '0px -2px');
        await motion.mouse.down();
        await motion.waitForFunction(() => getComputedStyle(document.querySelector('[data-active] .v11-actions .v11-button')).scale === '0.98');
        await motion.mouse.move(10,10);
        await motion.mouse.up();
        assert.ok(await motion.locator('.v14-reveal:not(.v14-visible)').count() > 0);
        await motion.locator('.v11-featured').scrollIntoViewIfNeeded();
        await motion.locator('.v11-featured .v14-visible').first().waitFor();
        await motion.locator('.v14-top').click();
        await motion.waitForFunction(() => scrollY === 0);
        await motion.locator('.v14-top').waitFor({state:'hidden'});
        await motion.evaluate(() => addEventListener('pageswap', e => sessionStorage.setItem('qa-view-transition', String(Boolean(e.viewTransition))), {once:true}));
        await motion.locator('#site-navigation a[href*="kategoriler/"]').click();
        await motion.waitForURL(/kategoriler/);
        assert.equal(await motion.evaluate(() => sessionStorage.getItem('qa-view-transition')), 'true');
        await motion.goBack();
        assert.match(motion.url(), /tril-hygiene\/$/);
        await motion.emulateMedia({reducedMotion:'reduce'});
        await motion.reload();
        await motion.evaluate(() => scrollTo(0,650));
        await motion.locator('.v14-top').click();
        assert.equal(await motion.evaluate(() => scrollY), 0);
      } finally { await motion.close(); }
    });

    await verify('Fluid targets, stable hero layout and responsive image transfers', async () => {
      const observations = [];
      for (const [width,height,ratio] of [[3840,2160,.85],[2560,1440,.88],[1920,1080,.90],[1440,900,.92],[1366,768,.92],[390,844,null]]) {
        const page = await browser.newPage({viewport:{width,height}, reducedMotion:'reduce'});
        try {
          await page.goto(`${base}?lang=tr`);
          const first = await page.locator('.v14-hero').boundingBox();
          const box = await page.locator('[data-active] .v14-scene-layout').boundingBox();
          if (ratio) assert.ok(Math.abs(box.width / width - ratio) < .015);
          await page.locator('[data-scene="1"]').click();
          const second = await page.locator('.v14-hero').boundingBox();
          assert.equal(first.height, second.height);
          const resources = await page.locator('[data-active] img').evaluateAll(async images => {
            await Promise.all(images.map(i => i.decode()));
            return images.map(i => ({ url:i.currentSrc, width:i.naturalWidth }));
          });
          for (const resource of resources) {
            const response = await page.request.head(resource.url);
            resource.bytes = Number(response.headers()['content-length']);
            assert.ok(response.ok());
          }
          assert.ok(resources.every(r => /-hero.*\.webp$/.test(r.url) && r.bytes > 0), JSON.stringify(resources));
          observations.push({ width,height,contentWidth:box.width,heroHeight:first.height,resources });
        } finally { await page.close(); }
      }
      await require('node:fs/promises').writeFile(require('node:path').join(out,'visual-performance.json'), JSON.stringify(observations,null,2));
    });

    await verify('No JavaScript leaves content and first hero visible', async () => {
      const plain = await browser.newPage({javaScriptEnabled:false});
      try {
        await plain.goto(base);
        assert.ok(await plain.locator('#hero-scene-1 h1').isVisible());
        assert.ok(await plain.locator('.v11-featured article').first().isVisible());
        assert.ok(await plain.locator('.v14-controls').isHidden());
      } finally { await plain.close(); }
    });
  } finally { await page.close(); }
};
