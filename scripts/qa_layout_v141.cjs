const { chromium } = require(process.env.TIRIL_PLAYWRIGHT || 'playwright');
const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const out = 'qa/v1.4.1';
const home = 'http://127.0.0.1:4181/tril-hygiene/';
const baseline = 'http://127.0.0.1:4182/tril-hygiene/';
const sizes = [[3840,2160],[2560,1440],[1920,1080],[1440,900],[1366,768],[1024,768],[768,1024],[390,844],[360,800]];
const languages = ['tr','en','ar','de','ru','es'];

async function main() {
  await fs.mkdir(out, { recursive:true });
  const browser = await chromium.launch({ executablePath:process.env.TIRIL_CHROME });
  try {
    const page = await browser.newPage({ reducedMotion:'reduce' });
    const consoleErrors = [];
    page.on('pageerror', e => consoleErrors.push(e.message));
    page.on('console', e => { if(e.type()==='error') consoleErrors.push(e.text()); });
    const route = async (url, lang, width, height) => {
      await page.setViewportSize({width,height});
      await page.goto(`${url}?lang=${lang}`);
      await page.evaluate(() => document.fonts.ready);
    };
    const metrics = () => page.evaluate(() => {
      const rect = selector => document.querySelector(selector).getBoundingClientRect();
      const sizes = selector => Array.from(document.querySelectorAll(selector), element => Math.round(element.getBoundingClientRect().height));
      const typography = selector => getComputedStyle(document.querySelector(selector)).fontSize;
      const offer = rect('.v11-offer');
      const featured = rect('#one-cikanlar .v11-products');
      const cats = rect('#urun-kategorileri .v11-category-grid');
      const featHeading = rect('#one-cikanlar > .v11-eyebrow');
      const imageElements = Array.from(document.querySelectorAll('#one-cikanlar figure img'));
      const columns = selector => getComputedStyle(document.querySelector(selector)).gridTemplateColumns.split(' ').length;
      return {
        lang:document.documentElement.lang, dir:document.dir, hero:Math.round(rect('.v14-hero').height),
        advantages:Math.round(rect('.v11-advantages').height), categoryCards:sizes('#urun-kategorileri .v11-category'),
        featuredCards:sizes('#one-cikanlar .v11-product'), imageAreas:sizes('#one-cikanlar figure a'),
        categoryColumns:columns('#urun-kategorileri .v11-category-grid'), featuredColumns:columns('#one-cikanlar .v11-products'),
        sectionGap:Math.round(featHeading.top-cats.bottom), offerGap:Math.round(offer.top-featured.bottom),
        contentRatio:rect('#one-cikanlar').width/innerWidth,
        headlineFonts:['#urun-kategorileri h2','#one-cikanlar h2','#one-cikanlar h3'].map(typography),
        sources:imageElements.map(i=>i.getAttribute('src')),
        containment:imageElements.map(i=>getComputedStyle(i).objectFit),
        overflow:document.documentElement.scrollWidth-document.documentElement.clientWidth,
      };
    });
    const prior = {};
    for (const [w,h] of sizes) {
      await route(baseline,'tr',w,h);
      prior[w] = await metrics();
    }
    const results = [];
    const failures = [];
    for (const lang of languages) {
      for (const [width,height] of sizes) {
        await route(home,lang,width,height);
        const m = await metrics();
        results.push({width,height,...m});
        try {
          assert.equal(m.lang,lang);
          assert.equal(m.dir,lang==='ar'?'rtl':'ltr');
          assert.equal(m.overflow,0);
          assert.deepEqual(m.headlineFonts,prior[width].headlineFonts);
          assert.deepEqual(m.sources,prior[width].sources);
          assert.ok(m.containment.every(fit=>fit==='contain'));
          assert.equal(m.categoryColumns,width>630?2:1);
          assert.equal(m.featuredColumns,width>630?3:1);
          assert.equal(new Set(m.imageAreas).size,1);
          if(width>630) assert.equal(new Set(m.featuredCards).size,1);
          if(width>=1024) {
            assert.ok(m.advantages>=110&&m.advantages<=130);
            assert.ok(m.categoryCards.every(h=>h>=320&&h<=350));
            assert.ok(m.featuredCards.every(h=>h>=300&&h<=360));
            assert.ok(m.imageAreas.every(h=>h>=230&&h<=260));
            if(width>=1366) assert.ok(m.sectionGap>=60&&m.sectionGap<=80&&m.offerGap>=60&&m.offerGap<=80);
          }
          if(lang==='tr') assert.equal(m.hero,prior[width].hero);
        } catch(e) {failures.push({lang,width,message:e.message});}
      }
    }
    await fs.writeFile(`${out}/layout-matrix.json`, JSON.stringify({results,prior,failures,consoleErrors},null,2));
    console.log('Home results',results.length,'failures',failures,'console',consoleErrors);
    const ready = () => page.evaluate(async () => {
      const visible = [...document.images].filter(i=>i.getAttribute('src')&&i.offsetWidth);
      for(const img of visible)img.loading='eager';
      await Promise.all(visible.map(i=>i.decode()));
    });
    const photo = (name,locator) => {
      const options = {path:`${out}/${name}.jpg`,type:'jpeg',quality:92,animations:'disabled'};
      return locator ? locator.screenshot({...options,style:'.v14-top { visibility:hidden }'}) : page.screenshot({...options,fullPage:true});
    };
    for(const [name,w,h] of [['desktop',1440,900],['mobile',390,844]]) {
      for(const [label,url] of [['v1.4',baseline],['v1.4.1',home]]) {
        await route(url,'tr',w,h);
        await ready();
        await photo(`${label}-${name}-full`);
      }
    }
    await route(home,'tr',1440,900);
    await ready();
    await photo('categories-close',page.locator('#urun-kategorileri'));
    await photo('featured-close',page.locator('#one-cikanlar'));
    await route(home,'ar',390,844);
    await ready();
    await photo('arabic-mobile-full');
    if(failures.length||consoleErrors.length) process.exitCode=1;
  } finally {await browser.close();}
}
main().catch(e=>{ console.error(e); process.exitCode=1; });
