const { chromium } = require(process.env.TIRIL_PLAYWRIGHT || 'playwright');
const fs = require('node:fs/promises');
const assert = require('node:assert/strict');

(async () => {
  const browser = await chromium.launch({ executablePath: process.env.TIRIL_CHROME });
  const out = process.env.TIRIL_QA_OUT || 'qa/v1.4.2';
  const base = process.env.TIRIL_PREVIEW || 'http://127.0.0.1:4183/tril-hygiene/';
  const previous = process.env.TIRIL_BASELINE;
  const routes = (await fs.readdir('site', {recursive:true})).map(p => p.replaceAll('\\','/')).filter(p => p.endsWith('index.html')).map(p => p.replace(/index\.html$/, ''));
  const sizes = [[3840,2160],[1440,900],[390,844]];
  const view = await browser.newPage({ reducedMotion:'reduce' });
  const errors = [];
  view.on('pageerror', e => errors.push(e.message));
  view.on('console', e => { if (e.type()==='error') errors.push(e.text()); });
  try {
    await fs.mkdir(out, {recursive:true});
    const results = [];
    for (const [width,height] of sizes) {
      await view.setViewportSize({width,height});
      for (const route of routes) {
        await view.goto(base + route + '?lang=tr');
        const scan = () => view.evaluate(async () => {
          const clean = url => url ? new URL(url, location.href).pathname.split('/').pop() : null;
          const images = [...document.images].filter(i => i.getAttribute('src') && i.getClientRects().length && !i.closest('[inert], [hidden], dialog:not([open])'));
          for (const image of images) image.loading='eager';
          await Promise.all(images.map(async image => {
            for (let attempt = 0; attempt < 3 && !image.naturalWidth; attempt++) {
              await image.decode().catch(() => {});
              if (!image.naturalWidth) await new Promise(resolve => setTimeout(resolve, 75));
            }
          }));
          const photos = images.map(i => {
            const box = i.getBoundingClientRect();
            const s = getComputedStyle(i);
            return { source:clean(i.getAttribute('src')), selected:clean(i.currentSrc), display:[Math.round(box.width),Math.round(box.height)], load:!!i.naturalWidth, fit:s.objectFit };
          });
          const backgrounds = [];
          for (const node of document.querySelectorAll('body *')) {
            if (!node.getClientRects().length) continue;
            for (const pseudo of [null,'::before','::after']) {
              const s = getComputedStyle(node,pseudo);
              for (const match of s.backgroundImage.matchAll(/url\("([^"]+)"\)/g)) {
                backgrounds.push({source:clean(match[1]), display:[Math.round(parseFloat(s.width)),Math.round(parseFloat(s.height))], fit:s.backgroundSize });
              }
            }
          }
          return {photos, backgrounds};
        });
        results.push({width,height,route,...await scan()});
        if (!route) {
          for (let scene=1;scene<4;scene++) {
            await view.locator(`[data-scene="${scene}"]`).click();
            results.push({width,height,route,scene:scene+1,...await scan()});
          }
        }
      }
    }
    await fs.writeFile(`${out}/image-browser-audit.json`,JSON.stringify({results,errors},null,2));
    const shots = [['home-4k','',3840,2160,null],['home-mobile','',390,844,null],
      ['categories','',1440,900,'#urun-kategorileri'],['featured','',1440,900,'#one-cikanlar'],
      ['tiril','markalar/tiril/',1440,900,null],['permissive','markalar/permissive/',1440,900,null],
      ['product','urunler/tiril-white-flowers-120/',1440,900,null]];
    for (const [version,url] of [['before',previous],['after',base]].filter(([,url])=>url)) {
      for (const [name,route,width,height,target] of shots) {
        await view.setViewportSize({width,height});
        await view.goto(url+route+'?lang=tr');
        await view.evaluate(async()=>{await document.fonts.ready; const photos=[...document.images].filter(i=>i.src&&i.offsetWidth&&!i.closest('[inert]'));for(const i of photos)i.loading='eager';await Promise.all(photos.map(i=>i.decode().catch(()=>{})));});
        const options={path:`${out}/${version}-${name}.jpg`,type:'jpeg',quality:92,animations:'disabled'};
        if (target) await view.locator(target).screenshot({...options,style:'.v14-top {visibility:hidden}'});
        else await view.screenshot(options);
      }
    }
    const failed = results.flatMap(row => row.photos.filter(i=>!i.load).map(i=>[row.route,i.source]));
    console.log({records:results.length, errors, failed});
    assert.deepEqual(errors,[]);
    assert.deepEqual(failed,[]);
  } finally { await browser.close(); }
})().catch(e=>{console.error(e);process.exitCode=1;});
