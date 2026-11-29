"""Build V1.3 products and visual renditions on the approved static catalog."""
from argparse import ArgumentParser
from html import escape
from pathlib import Path
from posixpath import normpath
from urllib.parse import urlsplit
import json
import re
import subprocess

from lxml import html
from prepare_visuals import ASSETS, CARD_SIZES, DETAIL_SIZES, SURFACE_PRODUCTS, prepare, read_plan, renditions, srcset

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / 'site'
ADDRESS = 'Taşlıca Mahallesi 70154 Cad. No: 10 G/8 Şehitkamil / GAZİANTEP'
PHONE = '+90 551 185 91 01'
EMAIL = 'info@acarhijyenurunleri.com'
HOURS = 'Pazartesi – Cumartesi: 08:30 – 18:30'
LOCALES = {'tr': 'Türkçe', 'en': 'English', 'ar': 'العربية', 'de': 'Deutsch', 'ru': 'Русский', 'es': 'Español'}
NAV = {'home': ('Anasayfa', ''), 'categories': ('Kategoriler', 'kategoriler/'), 'catalog': ('E-Katalog', 'e-katalog/'), 'about': ('Hakkımızda', 'hakkimizda/'), 'contact': ('İletişim', 'iletisim/')}
BRANDS = {'tiril': 'TİRİL', 'permissive': 'Permissive'}
BRAND_MEDIA = {
    'tiril': ('tiril-logo-original.jpg', 'tiril-white-flowers-120.jpg', '120 yaprak ıslak mendiller ve Premium Series 100 adet yüzey temizlik havluları.'),
    'permissive': ('permissive-logo.png', 'permissive-wet-wipes-collection.jpg', '90 ve 120 yaprak ıslak mendil ile 100 yaprak yüzey temizlik havlusu serileri.'),
}
SITE_LOGO = '<img src="~/assets/tiril-logo-original.jpg" width="4984" height="1857" alt="TİRİL">'
FILTERS = {'': 'Tümü', 'yuzey-temizlik-havlusu': 'Yüzey Temizlik Havlusu', 'islak-mendil': 'Islak Mendil', 'islak-mendil-90': '90’lı Islak Mendil', 'islak-mendil-120': '120’li Islak Mendil'}
ICONS = {
    'pin': '<path d="M20 10c0 5-8 11-8 11S4 15 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.4"/>',
    'phone': '<path d="m7 3 3 5-2.2 2a17 17 0 0 0 6.2 6.2l2-2.2 5 3c.4.3.2 2-.6 3-1 1.3-3.5 1.2-6.2.2C8.1 18 4 13.9 2.7 8.6 2 5.7 2.6 3.3 4 3Z"/>',
    'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    'quote': '<path d="M6 3h8l4 4v14H6zM14 3v5h4M9 12h6m-6 4h5"/>',
    'arrow': '<path d="M5 12h14m-6-6 6 6-6 6"/>',
    'chevron': '<path d="m6 9 6 6 6-6"/>',
    'menu': '<path d="M4 6h16M4 12h16M4 18h16"/>',
    'shield': '<path d="M12 2c3 2 6 3 9 4v6c0 5-5 8-9 10-4-2-9-5-9-10V6c3-1 6-2 9-4Z"/><path d="m8 12 3 3 5-6"/>',
    'box': '<path d="m12 2 10 5v10l-10 5-10-5V7L12 2Zm-10 5 10 5 10-5m-10 5v10"/>',
    'support': '<path d="m2 11 3-6 4 2-3 7Zm20 0-3-6-4 2 3 7ZM8 8l3-2 3 1 4 6m-12 1 6 5 5-4m-7-4 2-2 3 3m-6 1 5 4"/>',
    'leaf': '<path d="M20 3c-5 2-11 0-15 5-3 4-1 9 3 10 6 2 11-3 12-15ZM3 21l10-10m-5 5v-4m4 1h4"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    'zoom': '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 5 5m-13-10.5h5m-2.5-2.5v5"/>',
}


def icon(name):
    return f'<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.55" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>'


def link(label, route, classes='', extra=''):
    return f'<a class="{classes}" href="~/{route}" {extra}>{label}</a>'


def quote(label='Toptan Teklif Al', classes='v11-button'):
    return f'<button type="button" class="{classes}" data-demo-disabled>{icon("quote")}{label}</button>'


def header(route):
    def nav_link(key):
        label, target = NAV[key]
        active = ' aria-current="page"' if route == target else ''
        return link(label, target, extra=f'data-i18n="{key}"{active}')

    brand_links = ''.join(link(name, f'markalar/{brand}/', extra=f'aria-current="page"' if route == f'markalar/{brand}/' else '') for brand, name in BRANDS.items())
    languages = ''.join(f'<option value="{code}" lang="{code}">{code.upper()} — {name}</option>' for code, name in LOCALES.items())
    return f'''<header class="v11-header">
      <div class="v11-wrap v11-top"><span>{icon('pin')}{ADDRESS}</span>
        <div><span>{icon('phone')}<bdi>{PHONE}</bdi></span><span>{icon('clock')}{HOURS}</span>
        <label class="v11-language"><span class="sr-only">Dil</span><select data-v11-language>{languages}</select></label></div></div>
      <div class="v11-wrap v11-bar">
        {link(SITE_LOGO, '', 'v11-logo', 'aria-label="TİRİL ana sayfa"')}
        <button type="button" class="v11-menu-toggle" aria-expanded="false" aria-controls="site-navigation" aria-label="Menüyü aç">{icon('menu')}</button>
        <nav id="site-navigation" class="v11-nav" aria-label="Ana menü">
          {nav_link('home')}
          <div class="v11-brands" data-v11-brands><button type="button" aria-expanded="false" aria-controls="brand-links"><span data-i18n="brands">Markalarımız</span>{icon('chevron')}</button><div id="brand-links" hidden>{brand_links}</div></div>
          {''.join(nav_link(key) for key in ('categories', 'catalog', 'about', 'contact'))}
          {quote('Teklif Al')}</nav></div><p class="v11-language-note" role="status" hidden></p></header>'''


def footer():
    return f'''<footer class="v11-footer"><div class="v11-wrap v11-footer-grid">
      <div>{link(SITE_LOGO, '', 'v11-logo')}
      <p>Gaziantep merkezli toptan hijyen ürünleri tedariki.</p></div>
      <div><h2>Hızlı Menü</h2>{''.join(link(label,path,extra=f'data-i18n="{key}"') for key,(label,path) in NAV.items())}</div>
      <div id="markalarimiz"><h2>Markalarımız</h2>{''.join(link(name,f'markalar/{brand}/') for brand,name in BRANDS.items())}</div>
      <div><h2>İletişim</h2><address>{ADDRESS}<br><bdi>{PHONE}</bdi><br><bdi>{EMAIL}</bdi><br>{HOURS}</address></div>
      </div><div class="v11-wrap v11-footer-end"><span>© <time data-current-year>2026</time> TİRİL Hygiene. Tüm hakları saklıdır.</span>
      <div>{link('Gizlilik','gizlilik/')}{link('Çerez Politikası','cerez-politikasi/')}</div>
      <a class="v12-credit" href="https://www.bartss.com/" target="_blank" rel="noopener noreferrer">Design &amp; Development by Bartss Creative Studio</a></div></footer>'''


def offer():
    return f'''<section class="v11-offer"><div class="v11-wrap"><div><h2>İşletmenize Özel Toptan Fiyat Teklifi Alın</h2>
      <p>Düzenli tedarik ve kurumsal çözümler için bizimle iletişime geçin.</p></div>
      {quote(classes='v11-button v11-button-light')}</div></section>'''


def parse(source):
    return html.document_fromstring(source.decode('utf-8'))


def source_files(baseline):
    if baseline:
        return {file.relative_to(baseline).as_posix().removesuffix('index.html'): file.read_bytes() for file in baseline.rglob('index.html')}
    paths = subprocess.check_output(['git', 'ls-tree', '-r', '--name-only', 'v1.0', 'site'], cwd=ROOT, text=True).splitlines()
    return {path.removeprefix('site/').removesuffix('index.html'): subprocess.check_output(['git', 'show', f'v1.0:{path}'], cwd=ROOT) for path in paths if path.endswith('/index.html')}


def read_products(pages, visuals):
    catalog = parse(pages['urunler/'])
    products = []
    for card in catalog.xpath('//*[@data-demo-category]'):
        route = card.xpath('.//h3/a/@href')[0].removeprefix('../')
        category = card.get('data-demo-category')
        detail = parse(pages[route]).xpath('//main')[0]
        specs = {label.text_content(): value.text_content() for label, value in zip(detail.xpath('.//dt'), detail.xpath('.//dd'), strict=True)}
        sku = detail.xpath('.//span[starts-with(text(),"Stok Kodu:")]/text()')
        paragraphs = [p.text_content().strip() for p in detail.xpath('.//p') if p.text_content().strip()]
        images = [Path(src).name for src in detail.xpath('.//img/@src')]
        products.append(dict(route=route, brand='permissive', category=category, count=int(specs['Yaprak'].split()[0]),
                             name=detail.xpath('.//h1')[0].text_content(), sku=sku[0].split(': ', 1)[1] if sku else None,
                             variant=specs.get('Koku') or ('Lavanta' if 'lavender' in images[0] else None),
                             description=paragraphs[-1], short_description=paragraphs[0], specs=specs, images=images, catalog='markalar/permissive/e-katalog/#' + category))
    for slug, variant in [('white-flowers', 'Beyaz Çiçekler'), ('rose', 'Gül'), ('remmy', 'Remmy Parfüm')]:
        products.append(dict(route=f'urunler/tiril-{slug}-120/', brand='tiril', category='islak-mendil-120', count=120,
                             name=f'TİRİL {variant} Kokulu Islak Mendil', sku=None, variant=variant,
                             description=f'{variant} kokulu, kapaklı 120 yaprak ıslak mendil.', short_description=f'{variant} kokulu 120 yaprak ıslak mendil.',
                             specs={'Marka': 'TİRİL', 'Yaprak': '120 adet', 'Koku': variant, 'Ambalaj': 'Kapaklı paket'},
                             images=[f'tiril-{slug}-120.jpg'], catalog='markalar/tiril/e-katalog/'))
    for slug, (variant, _) in SURFACE_PRODUCTS.items():
        image = visuals[slug]
        products.append(dict(route=f'urunler/{slug}/', brand='tiril', category='yuzey-temizlik-havlusu', count=100,
                             name=f'TİRİL {variant} Kokulu Çok Amaçlı Yüzey Temizlik Havlusu', sku=None,
                             variant=f'{variant} kokulu', status='draft', series='Premium Series',
                             description='Ambalaj üzerinde beyaz sirke ve bikarbonat belirtilir.',
                             short_description=f'Premium Series · {variant} kokulu · 100 adet',
                             specs={'Marka':'TİRİL','Seri':'Premium Series','Kategori':'Yüzey Temizlik Havlusu',
                                    'Yaprak':'100 adet','Varyant':f'{variant} kokulu',
                                    'Ambalaj üzerindeki içerik':'Beyaz sirke ve bikarbonat'},
                             images=[image['original']], responsive=image, catalog='markalar/tiril/e-katalog/'))
    return products


def responsive_image(asset, alt, sizes, *, classes='', priority=False, deferred=False):
    loading = 'fetchpriority="high" loading="eager"' if priority else 'loading="lazy" decoding="async"'
    prefix = 'data-' if deferred else ''
    return f'<img class="{classes}" {prefix}src="~/assets/{asset["src"]}" {prefix}srcset="{srcset(asset)}" sizes="{sizes}" width="{asset["width"]}" height="{asset["height"]}" alt="{escape(alt)}" {loading}>'


def product_cards(products, compact=False):
    layout = 'v11-products' if compact else 'v11-products v12-product-grid'
    cards = []
    for p in products:
        slug = p['route'].split('/')[1]
        classes = 'v11-product v13-contain' if compact and p.get('contain') else 'v11-product'
        alias = ' data-v13-category-alias="yuzey-temizlik-havlusu-100"' if p['category'] == 'yuzey-temizlik-havlusu' and p['count'] == 100 else ''
        if p.get('responsive'):
            sizes = '(max-width: 630px) calc(100vw - 64px), (max-width: 1023px) 29vw, min(29vw, 620px)' if compact else CARD_SIZES
            photo = responsive_image(p['responsive'], p['name'], sizes)
        else:
            photo = f'<img src="~/assets/{p["images"][0]}" alt="{escape(p["name"])}" loading="lazy">'
        label = escape(p.get('label') or p['name'])
        cards.append(f'''<article class="{classes}" data-product="{slug}" data-v11-brand="{p['brand']}" data-v11-category="{p['category']}"{alias}>
      <figure>{link(photo, p['route'])}</figure>
      <div><h3 data-i18n="product.{slug}.name">{label}</h3><p>{p['count']} <span data-i18n="product.sheets">yaprak</span></p>{link('<span data-i18n="product.details">Detayı İncele</span> '+icon('arrow'),p['route'],'v11-button v11-outline v11-small')}</div></article>''')
    return f'<div class="{layout}">{"".join(cards)}</div>'


def category_cards(slots):
    cards = [('surface','yuzey-temizlik-havlusu','Yüzey Temizlik<br> Havlusu','Çok amaçlı ve pratik temizlik.'),
             ('wipes','islak-mendil','Islak Mendil','Günlük kullanıma uygun ürünler.')]
    rendered = []
    for name,slug,label,desc in cards:
        asset = slots.get('category-' + name)
        photo = responsive_image(asset, '', '(max-width: 630px) 61vw, 370px', classes='v13-category-photo') if asset else ''
        rendered.append(link(f'{photo}<h3 data-i18n="category.{slug}.name">{label}</h3><p data-i18n="category.{slug}.description">{desc}</p><span>{icon("arrow")}</span>',f'kategoriler/{slug}/',f'v11-category v11-category-{name}'))
    return f'<div class="v11-category-grid">{"".join(rendered)}</div>'


def hero_slider(products, slots):
    scenes = [
        ('TİRİL | TOPTAN ISLAK MENDİL ÇÖZÜMLERİ', 'Islak mendilde güvenilir toptan çözüm ortağınız',
         'Kurumsal müşteriler için geniş ürün gamı ve TİRİL güvencesi.',
         quote() + '<a class="v11-button v11-outline" href="#markalarimiz">Markalarımızı Keşfet</a>', []),
        ('TİRİL · 120', 'Her dokunuşta ferahlık.', 'Beyaz Çiçekler, Gül ve Remmy Parfüm koleksiyonu.',
         link('TİRİL Koleksiyonunu Keşfet', 'markalar/tiril/', 'v11-button'), ['tiril-white-flowers-120','tiril-rose-120','tiril-remmy-120']),
        ('TİRİL · 100', 'Temizlikte pratik çözümler.', 'İki farklı kokuyla 100 adet çok amaçlı yüzey temizlik havlusu.',
         link('Yüzey Temizlik Ürünlerini Keşfet', 'kategoriler/yuzey-temizlik-havlusu/?marka=tiril', 'v11-button'),
         ['tiril-fresh-surface-cleaning-100','tiril-cherry-blossom-surface-cleaning-100']),
        ('Permissive', 'Günlük hijyende ferahlık.', 'Islak mendil ve yüzey temizlik havlusu koleksiyonunu inceleyin.',
         link('Permissive Koleksiyonunu Keşfet', 'markalar/permissive/', 'v11-button'), []),
    ]
    by_slug = {p['route'].split('/')[1]: p for p in products}
    slides = []
    dots = []
    for idx, (eyebrow, title, desc, actions, slugs) in enumerate(scenes):
        if slugs:
            photos = []
            for slug in slugs:
                item = by_slug[slug]
                asset = item.get('responsive') or renditions(ASSETS / item['images'][0], slug + '-hero', (480, 960), lossless=False, maximum=1440)
                photos.append(responsive_image(asset, item['name'], '(max-width: 650px) 46vw, 27vw', deferred=True))
            media = f'<div class="v14-collection v14-count-{len(slugs)}">{"".join(photos)}</div>'
        else:
            asset = slots.get('hero-home' if idx == 0 else 'hero-permissive')
            media = responsive_image(asset, '', '(max-width: 650px) 100vw, 64vw', classes='v14-hero-photo', priority=idx == 0, deferred=idx != 0) if asset else (
                '<img class="v14-hero-photo" src="~/assets/v11-hero-reference.webp" alt="" width="1006" height="281" fetchpriority="high">')
        active = ' data-active' if idx == 0 else ' inert'
        heading = 'h1' if idx == 0 else 'h2'
        slides.append(f'''<article id="hero-scene-{idx+1}" class="v14-slide"{active}>
          <div class="v11-wrap v14-scene-layout"><div class="v14-scene-copy">
          <p class="v11-eyebrow">{eyebrow}</p><{heading}>{title}</{heading}>
          <p>{desc}</p><div class="v11-actions">{actions}</div></div>
          <div class="v14-scene-media">{media}</div></div></article>''')
        current = ' aria-current="true"' if idx == 0 else ''
        dots.append(f'<button type="button" data-scene="{idx}" aria-controls="hero-scene-{idx+1}" aria-label="{title}"{current}></button>')
    arrow = icon('arrow')
    return f'''<section class="v14-hero" data-slider aria-label="Öne çıkan koleksiyonlar">
      <div class="v14-stage">{"".join(slides)}</div>
      <div class="v11-wrap v14-controls" hidden>
      <div class="v14-progress" aria-hidden="true"><i></i></div>
      <button type="button" data-prev aria-label="Önceki sahne">{arrow}</button>
      <div class="v14-dots">{"".join(dots)}</div>
      <button type="button" data-next aria-label="Sonraki sahne">{arrow}</button>
      <button type="button" data-pause aria-pressed="false"><span>Duraklat</span><span hidden>Oynat</span></button>
      <span class="v14-sr" data-slide-status aria-live="polite"></span></div></section>'''


def home(featured, slots, products):
    advantages = [('shield','Güvenilir Kalite','Ürün bilgilerine kolay erişim.'), ('box','Geniş Ürün Gamı','İhtiyaca uygun seçenekler.'),
                  ('support','Kurumsal Destek','Toptan alımlar için iletişim.'), ('leaf','Sürdürülebilir Yaklaşım','Planlı toptan tedarik.')]
    return f'''{hero_slider(products, slots)}
      <section class="v11-wrap v11-advantages" aria-label="Kurumsal avantajlar">{''.join(f'<div>{icon(mark)}<div><h2>{title}</h2><p>{desc}</p></div></div>' for mark,title,desc in advantages)}</section>
      <section class="v11-wrap v11-home-section" id="urun-kategorileri"><div class="v11-section-heading"><div><p class="v11-eyebrow">Ürün Kategorileri</p><h2>Ürün Kategorileri</h2><p>Toptan ıslak mendil ürünlerimizi kategorilere göre keşfedin.</p></div>{link('Tüm Kategoriler '+icon('arrow'),'kategoriler/','v11-text-link')}</div>{category_cards(slots)}</section>
      <section class="v11-wrap v11-home-section v11-featured" id="one-cikanlar"><p class="v11-eyebrow">Öne Çıkan Ürünler</p><h2>Öne Çıkan Ürünler</h2><p>Toptan alımlara uygun ürünlerimizi keşfedin.</p>{product_cards(featured, compact=True)}</section>{offer()}'''


def title_block(title, description='', label=''):
    return f'<div class="v11-page-title">{f"<p class=v11-eyebrow>{label}</p>" if label else ""}<h1>{title}</h1>{f"<p>{description}</p>" if description else ""}</div>'


def listing(products, route='urunler/', category='', brand=''):
    if brand:
        choices = {'': f'Tümü ({len(products)})'}
        for key, label in [('islak-mendil-90', '90’lı Islak Mendil'), ('islak-mendil-120', '120’li Islak Mendil'),
                           ('yuzey-temizlik-havlusu-100', '100’lü Yüzey Temizlik Havlusu')]:
            source_category = 'yuzey-temizlik-havlusu' if key.endswith('-100') else key
            count = sum(p['category'] == source_category and (not key.endswith('-100') or p['count'] == 100) for p in products)
            if count:
                choices[key] = f'{label} ({count})'
    elif category == 'islak-mendil':
        choices = {key: FILTERS[key] for key in ('islak-mendil', 'islak-mendil-90', 'islak-mendil-120')}
    elif category:
        choices = {category: FILTERS[category]}
    else:
        choices = FILTERS
    category_links = ''.join(link(label, route + (f'?kategori={key}' if key else ''), 'v11-button v11-outline v11-small', f'data-v11-filter="{key}" data-i18n="category.{key or "all"}.name"' + (' aria-current="true"' if key==category else '')) for key,label in choices.items())
    brand_links = '' if brand else ''.join(link(label, route + (f'?marka={key}' if key else ''), 'v11-button v11-outline v11-small', f'data-v12-brand-filter="{key}"' + (' aria-current="true"' if not key else '')) for key,label in {'': 'Tüm Markalar', **BRANDS}.items())
    brand_controls = f'<div class="v12-brand-filters" aria-label="Ürün markaları">{brand_links}</div>' if brand_links else ''
    return f'''<div class="v11-filters" aria-label="Ürün kategorileri" data-v11-default="{category}">{category_links}</div>{brand_controls}
      <p class="v12-no-results" role="status" hidden>Bu marka ve kategori için listelenen ürün bulunmuyor.</p>{product_cards(products)}'''


def brand_page(brand, products, slots):
    title = BRANDS[brand]
    logo, photo, description = BRAND_MEDIA[brand]
    selected = [p for p in products if p['brand'] == brand]
    asset = slots.get('hero-' + brand)
    picture = responsive_image(asset, f'{title} ambalajları', '(max-width: 630px) 92vw, 53vw', classes='v13-brand-photo', priority=True) if asset else f'<img src="~/assets/{photo}" alt="{title} ambalajları">'
    brand_logo = f'<img src="~/assets/{logo}" alt="{title} logosu">' if brand != 'tiril' else ''
    return f'''<section class="v12-brand-hero" data-brand-theme="{brand}"><div class="v11-wrap v12-brand-layout">
      <div class="v12-brand-copy">{brand_logo}
      {title_block(title, description, 'Markalarımız')}<div class="v11-actions">{link('E-Katalog',f'markalar/{brand}/e-katalog/','v11-button v11-outline')}{quote()}</div></div>
      <figure>{picture}</figure></div></section>
      <section class="v11-wrap v11-page v12-section"><h2 class="v12-section-title">{title} Ürünleri</h2>{listing(selected, f'markalar/{brand}/', brand=brand)}</section>{offer()}'''


def product_detail(p, products):
    brand = BRANDS[p['brand']]
    name = escape(p['name'])
    specs = dict(p['specs'])
    if p['sku']:
        specs['Ürün kodu'] = p['sku']
    rows = ''.join(f'<div><dt>{escape(key)}</dt><dd>{escape(value)}</dd></div>' for key,value in specs.items())
    original = p['images'][0]
    optimized = p.get('responsive')
    main_photo = responsive_image(optimized, p['name'] + ' ambalaj görseli', DETAIL_SIZES, priority=True) if optimized else f'<img src="~/assets/{original}" alt="{name} ambalaj görseli">'
    dialog_src = f' src="~/assets/{original}"' if not optimized else ''
    gallery_flag = ' data-gallery-original' if optimized else ''
    thumbs = '' if optimized else ''.join(f'<button type="button" data-gallery-thumb="{i}" aria-label="{i+1}. ürün görseli" aria-pressed="{str(i==0).lower()}"><img src="~/assets/{file}" alt=""></button>' for i,file in enumerate(p['images']))
    gallery = f'''<div class="v12-gallery" data-v12-gallery>
      <a href="~/assets/{original}" class="v12-gallery-main" data-gallery-open{gallery_flag} aria-label="Ürün görselini büyüt">
        {main_photo}<span>{icon('zoom')}</span></a>
      <div class="v12-thumbnails" aria-label="Ürün görselleri" {'hidden' if len(p['images']) == 1 else ''}>{thumbs}</div>
      <dialog class="v12-lightbox" aria-label="Büyük ürün görseli">
        <button type="button" class="v12-lightbox-close" data-gallery-close aria-label="Büyük görseli kapat" autofocus>×</button>
        <img{dialog_src} alt="{name} ambalaj görseli">
        <div class="v12-lightbox-controls" {'hidden' if len(p['images']) == 1 else ''}>
          <button type="button" data-gallery-step="-1" aria-label="Önceki görsel">←</button><span data-gallery-counter aria-live="polite"></span>
          <button type="button" data-gallery-step="1" aria-label="Sonraki görsel">→</button></div></dialog></div>'''
    related = sorted((q for q in products if q['brand']==p['brand'] and q['route']!=p['route']), key=lambda q: q['category']!=p['category'])[:3]
    draft = '<p class="v12-draft">Ürün adı ve teknik bilgiler müşteri onayına tabidir.</p>' if p.get('status') == 'draft' else ''
    return f'''<section class="v11-wrap v11-page v11-detail v12-section">{link(brand+' ürünleri',f"markalar/{p['brand']}/",'v11-text-link')}
      <div class="v11-detail-grid">{gallery}<div class="v12-detail-copy">
      {title_block(name,escape(p['short_description']),brand)}{draft}<h2>Teknik Özellikler</h2><dl>{rows}</dl>
      <details class="v12-description"><summary>Ürün Açıklaması</summary><p>{escape(p['description'])}</p></details>
      <div class="v11-actions">{quote()}{link(brand+' E-Katalog',p['catalog'],'v11-button v11-outline')}</div>
      </div></div></section><section class="v11-wrap v12-section v12-related"><h2 class="v12-section-title">İlgili Ürünler</h2>{product_cards(related)}</section>'''


def subhero(title, description, label='', photo=None):
    picture = responsive_image(photo, '', '(max-width: 630px) 100vw, 56vw', classes='v13-about-photo') if photo else ''
    return f'<section class="v12-subhero">{picture}<div class="v11-wrap">{title_block(title, description, label)}</div></section>'


def catalog_hub():
    cards = []
    for brand, title in BRANDS.items():
        logo, photo, description = BRAND_MEDIA[brand]
        cards.append(f'''<article class="v12-panel v12-catalog-card" data-brand-theme="{brand}"><figure><img src="~/assets/{photo}" alt="{title} ürün koleksiyonu"></figure>
          <div><img class="v12-catalog-logo" src="~/assets/{logo}" alt="{title} logosu"><h2>{title} E-Katalog</h2><p>{description}</p>
          {link('Kataloğu İncele',f'markalar/{brand}/e-katalog/','v11-button v11-outline',f'data-catalog-brand="{brand}"')}</div></article>''')
    return subhero('E-Katalog', 'İncelemek istediğiniz markayı seçin.', 'Ürün Katalogları') + f'<section class="v11-wrap v12-section v12-pair">{"".join(cards)}</section>'


def permissive_catalog(source):
    catalog = parse(source).xpath('//main/div[contains(@class,"catalog-page")]')[0]
    for node in catalog.xpath('.//*[@href or @src]'):
        for attr in ('href','src'):
            value = node.get(attr)
            if not value or value.startswith('#'):
                continue
            url = urlsplit(value)
            target = normpath('e-katalog/' + url.path)
            target = '' if target == '.' else target + ('/' if url.path.endswith('/') else '')
            node.set(attr,'~/' + target + ('?'+url.query if url.query else '') + ('#'+url.fragment if url.fragment else ''))
    catalog.xpath('.//div[contains(@class,"catalog-breadcrumb")]')[0].drop_tree()
    return f'<div class="v11-wrap v12-catalog-back">{link("E-Kataloglar","e-katalog/","v11-text-link")}</div>' + html.tostring(catalog, encoding='unicode')


def about_page(slots):
    brands = ''.join(f'''<article class="v12-panel v12-about-brand"><img src="~/assets/{BRAND_MEDIA[k][0]}" alt="{name} logosu"><h3>{name}</h3>
      <p>{BRAND_MEDIA[k][2]}</p>{link('Markayı İncele',f'markalar/{k}/','v11-text-link')}</article>''' for k,name in BRANDS.items())
    return subhero('Hakkımızda', 'Gaziantep merkezli toptan hijyen ürünleri tedariki.', 'Kurumsal', slots.get('about-corporate')) + f'''
      <div class="v11-wrap v12-section v12-about"><section><h2 class="v12-section-title">Acar Hijyen Ürünleri</h2>
        <p>Acar Hijyen Ürünleri, Gaziantep merkezli olarak ıslak mendil ve yüzey temizlik havlusu tedarik eder. Otel, restoran, fabrika, okul, hastane ve site yönetimlerine Türkiye genelinde toptan hizmet sunar.</p></section>
        <section><h2 class="v12-section-title">Markalarımız</h2><div class="v12-pair">{brands}</div></section>
        <section class="v12-pair"><article class="v12-panel"><h2>Misyon</h2><p>İşletmelerin hijyen standartlarını erişilebilir maliyetle yükseltmek.</p></article>
        <article class="v12-panel"><h2>Vizyon</h2><p>Güneydoğu’da işletmelerin güvendiği bir hijyen tedarik ortağı olmak.</p></article></section>
        <section class="v12-panel"><h2>Kurumsal Değerler</h2><p class="v12-draft">Müşteri onayına sunulan taslak</p>
        <ul><li>Ürün bilgilerini açık ve anlaşılır sunmak.</li><li>İş birliğinde düzenli iletişim kurmak.</li><li>Tedarik planını işletmenin ihtiyacına göre oluşturmak.</li></ul></section>
        <section><h2 class="v12-section-title">Toptan Tedarik ve İş Birliği</h2><p>Düzenli tedarik, teslimat takvimi ve koli bazlı teklif için ekibimizle iletişime geçin.</p>
        <div class="v11-actions">{link('İletişim','iletisim/','v11-button v11-outline')}{quote()}</div></section></div>{offer()}'''


def contact_page():
    contact = [('pin','Adres',ADDRESS),('phone','Telefon',f'<bdi>{PHONE}</bdi>'),('mail','E-posta',f'<bdi>{EMAIL}</bdi>'),('clock','Çalışma saatleri',HOURS)]
    rows = ''.join(f'<div>{icon(mark)}<div><dt>{label}</dt><dd>{value}</dd></div></div>' for mark,label,value in contact)
    fields = ''.join(f'<label>{label}<input type="{kind}" autocomplete="off"></label>' for label,kind in [('Ad Soyad','text'),('Firma Adı','text'),('Telefon','tel'),('E-posta','email')])
    return subhero('İletişim', 'Toptan tedarik ve ürün bilgileri için iletişim kanallarımız.', 'İş Birliği') + f'''
      <div class="v11-wrap v12-section v12-contact"><section class="v12-panel"><h2>Firma Bilgileri</h2><dl>{rows}</dl></section>
        <section class="v12-panel"><h2>Teklif Talebi</h2><p id="contact-demo-note">Demo formu. Bilgi girişi ve gönderim kapalıdır.</p>
          <form aria-describedby="contact-demo-note" data-demo-form autocomplete="off"><fieldset disabled class="v12-contact-fields">{fields}
            <label>İlgilenilen marka<select><option>Marka seçin</option><option>TİRİL</option><option>Permissive</option></select></label>
            <label>İlgilenilen ürün kategorisi<select><option>Kategori seçin</option><option>Yüzey Temizlik Havlusu</option><option>90’lı Islak Mendil</option><option>120’li Islak Mendil</option></select></label>
            <label class="v12-contact-message">Mesaj<textarea rows="4"></textarea></label></fieldset>
            {quote('Teklif Talebi Gönder')}</form></section></div>'''


def document(source, route, main=None, title=None, hero=None):
    doc = parse(source)
    inner = doc.xpath('//main')[0]
    head = doc.find('head')
    for item in doc.xpath('//link[@as="image"]'):
        item.drop_tree()
    if title:
        head.find('title').text = f'{title} | TİRİL Hygiene'
        for meta in head.xpath('./meta[@name="description"]'):
            meta.set('content', f'{title} — TİRİL Hygiene')
    head.xpath('./meta[@name="author"]')[0].set('content', 'TİRİL Hygiene')
    base = '../' * len(route.strip('/').split('/')) if route else './'
    head.append(html.Element('link', rel='icon', type='image/jpeg', href=f'{base}assets/tiril-logo-original.jpg'))
    head.append(html.Element('link', rel='stylesheet', href=f'{base}assets/v11.css'))
    head.append(html.Element('script', src=f'{base}assets/v11.js', defer=''))
    head.append(html.Element('link', rel='stylesheet', href=f'{base}assets/v12.css'))
    head.append(html.Element('script', src=f'{base}assets/v12.js', defer=''))
    head.append(html.Element('script', src=f'{base}assets/locales.js', defer=''))
    head.append(html.Element('script', src=f'{base}assets/i18n.js', defer=''))
    head.append(html.Element('script', src=f'{base}assets/v14.js', defer=''))
    if main and 'v13-' in main:
        head.append(html.Element('link', rel='stylesheet', href=f'{base}assets/v13.css'))
    head.append(html.Element('link', rel='stylesheet', href=f'{base}assets/v14.css'))
    if not route:
        attributes = {'rel':'preload','as':'image','fetchpriority':'high'}
        if hero:
            attributes.update(imagesrcset=srcset(hero), imagesizes='(max-width: 630px) 100vw, 66vw')
        else:
            attributes['href'] = '~/assets/v11-hero-reference.webp'
        head.append(html.Element('link', **attributes))
    if main is not None:
        inner = html.fragment_fromstring(main, create_parent='main')
    inner.set('id','icerik')
    inner.set('lang','tr')
    inner.set('class','v11-main')
    for i, heading in enumerate(inner.xpath('.//h1')):
        heading.set('data-i18n', f'page.{route or "home"}.heading.{i}')
    for i, paragraph in enumerate(inner.xpath('.//p[not(@data-i18n) and not(ancestor::article)]')):
        paragraph.set('data-i18n', f'page.{route or "home"}.paragraph.{i}')
    body = doc.find('body')
    for child in list(body):
        body.remove(child)
    body.append(html.fragment_fromstring('<a class="v11-skip" href="#icerik">İçeriğe geç</a>'))
    body.append(html.fragment_fromstring(header(route)))
    body.append(inner)
    body.append(html.fragment_fromstring(footer()))
    body.append(html.fragment_fromstring('<button type="button" class="v14-top" hidden aria-label="Sayfanın başına dön"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 19V5m-6 6 6-6 6 6"/></svg></button>'))
    doc.set('class','theme-tril v11 v12')
    result = html.tostring(doc, encoding='unicode', doctype='<!doctype html>')
    result = result.replace('~/assets/', f'{base}assets/')
    return re.sub(r'(href|src)="~/', rf'\1="{base}', result)


def build(pages, visual_sources):
    plan = read_plan()
    visual_products, slots = prepare(plan, visual_sources)
    products = read_products(pages, visual_products)
    by_slug = {p['route'].split('/')[1]:p for p in products}
    featured_plan = plan['featured']
    selection = featured_plan['selections'][featured_plan['active']]
    if len(selection) != 3 or len({item['product'] for item in selection}) != 3:
        raise ValueError('The featured selection requires exactly three distinct products')
    featured = [{**by_slug[item['product']], **item} for item in selection]
    wipes = [p for p in products if p['category'].startswith('islak-mendil-')]
    tiril = [p for p in products if p['brand']=='tiril']
    category_nav = '<nav class="v12-subcategories" aria-label="Islak Mendil alt kategorileri">' + ''.join(link(FILTERS[k], f'kategoriler/{k}/', 'v11-text-link') for k in ('islak-mendil-90','islak-mendil-120')) + '</nav>'
    new = {
        '': ('Anasayfa', home(featured, slots, products)),
        'urunler/': ('Ürün Kataloğu', subhero('Ürün Kataloğu','Koleksiyonları marka ve kategoriye göre keşfedin.') + f'<section class="v11-wrap v12-section">{listing(products)}</section>'),
        'kategoriler/': ('Ürün Kategorileri', subhero('Ürün Kategorileri','İhtiyacınıza uygun ürün grubunu seçin.') + f'<section class="v11-wrap v12-section v12-category-index">{category_cards(slots)}{category_nav}</section>'),
        'kategoriler/islak-mendil/': ('Islak Mendil', subhero('Islak Mendil','90 ve 120 yapraklı ıslak mendil grupları.') + f'<section class="v11-wrap v12-section">{listing(wipes,"kategoriler/islak-mendil/", "islak-mendil")}{category_nav}</section>'),
        'hakkimizda/': ('Hakkımızda', about_page(slots)),
        'iletisim/': ('İletişim', contact_page()),
        'gizlilik/': ('Demo Gizlilik Bilgisi', subhero('Demo Gizlilik Bilgisi','Bu statik önizlemede teklif formu bilgi kabul etmez.') + '<div class="v11-wrap v12-section"><p class="v12-panel">Yerel dil önizleme tercihi tarayıcı sekmesinin oturumunda saklanır.</p></div>'),
        'cerez-politikasi/': ('Demo Çerez Bilgisi', subhero('Demo Çerez Bilgisi','Demo uygulaması çerez yazmaz.') + '<div class="v11-wrap v12-section"><p class="v12-panel">Yerel dil önizleme tercihi çerez yerine sekme oturumu içinde saklanır.</p></div>'),
        'e-katalog/': ('E-Katalog', catalog_hub()),
        'markalar/permissive/e-katalog/': ('Permissive E-Katalog', permissive_catalog(pages['e-katalog/'])),
        'markalar/tiril/e-katalog/': ('TİRİL E-Katalog', subhero('TİRİL E-Katalog','Onaylı katalog PDF’si bekleniyor. Bu önizleme beş ürünlük koleksiyonu gösterir.') + f'''<section class="v11-wrap v12-section"><div class="v11-actions">{link('E-Kataloglar','e-katalog/','v11-button v11-outline')}
              <button class="v11-button v11-outline" data-v12-print type="button">Ürün Listesini Yazdır</button></div>{product_cards(tiril)}</section>'''),
    }
    for brand,label in BRANDS.items():
        new[f'markalar/{brand}/'] = (label, brand_page(brand, products, slots))
    for p in products:
        new[p['route']] = (p['name'], product_detail(p, products))
    for category in ('yuzey-temizlik-havlusu','islak-mendil-90','islak-mendil-120'):
        route = f'kategoriler/{category}/'
        selection = [p for p in products if p['category']==category]
        title = FILTERS[category]
        new[route] = (title, subhero(title,'Markalara göre ürünleri inceleyin.','Ürün Kategorileri') + f'<section class="v11-wrap v12-section">{listing(selection,route,category)}{link("Tüm Kategoriler","kategoriler/","v11-text-link")}</section>')
    for route in sorted(pages.keys() | new.keys()):
        title, main = new.get(route, (None,None))
        output = SITE / route / 'index.html'
        output.parent.mkdir(parents=True, exist_ok=True)
        # New nested routes inherit only the V1.0 head; their paths need rebasing.
        source = pages.get(route)
        if source is None:
            prefix = '../' * len(route.strip('/').split('/'))
            source = re.sub(rb'(href|src)="\./assets/', lambda m: m[1]+b'="'+prefix.encode()+b'assets/', pages[''])
        output.write_text(document(source,route,main,title,slots.get('hero-home')),encoding='utf-8',newline='\n')
    (SITE/'assets'/'products-v11.json').write_text(json.dumps(products,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    return products


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--baseline', type=Path, help='V1.0 site directory. Defaults to the v1.0 Git tag.')
    parser.add_argument('--visual-sources', type=Path, default=ROOT/'visual-source', help='Folder of approved editorial WebP originals')
    args = parser.parse_args()
    build(source_files(args.baseline), args.visual_sources)
