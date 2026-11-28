"""Apply the V1.1 presentation to the archived static V1.0 routes."""
from argparse import ArgumentParser
from html import escape
from pathlib import Path
import json
import re
import subprocess

from lxml import html

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / 'site'
ADDRESS = 'Taşlıca Mahallesi 70154 Cad. No: 10 G/8 Şehitkamil / GAZİANTEP'
PHONE = '+90 551 185 91 01'
EMAIL = 'info@acarhijyenurunleri.com'
HOURS = 'Pazartesi – Cumartesi: 08:30 – 18:30'
LOCALES = {'tr': 'Türkçe', 'en': 'English', 'ar': 'العربية', 'de': 'Deutsch', 'ru': 'Русский', 'es': 'Español'}
NAV = {'home': ('Anasayfa', ''), 'categories': ('Kategoriler', 'kategoriler/'), 'catalog': ('E-Katalog', 'e-katalog/'), 'about': ('Hakkımızda', 'hakkimizda/'), 'contact': ('İletişim', 'iletisim/')}
BRANDS = {'tiril': 'TİRİL', 'permissive': 'Permissive'}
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
        {link('<img src="~/assets/tiril-logo.png" width="1986" height="792" alt="TİRİL Islak Mendil">', '', 'v11-logo', 'aria-label="TİRİL ana sayfa"')}
        <button type="button" class="v11-menu-toggle" aria-expanded="false" aria-controls="site-navigation" aria-label="Menüyü aç">{icon('menu')}</button>
        <nav id="site-navigation" class="v11-nav" aria-label="Ana menü">
          {nav_link('home')}
          <div class="v11-brands" data-v11-brands><button type="button" aria-expanded="false" aria-controls="brand-links"><span data-i18n="brands">Markalarımız</span>{icon('chevron')}</button><div id="brand-links" hidden>{brand_links}</div></div>
          {''.join(nav_link(key) for key in ('categories', 'catalog', 'about', 'contact'))}
          {quote('Teklif Al')}</nav></div><p class="v11-language-note" role="status" hidden></p></header>'''


def footer():
    return f'''<footer class="v11-footer"><div class="v11-wrap v11-footer-grid">
      <div>{link('<img src="~/assets/tiril-logo.png" width="1986" height="792" alt="TİRİL Islak Mendil">', '', 'v11-logo')}
      <p>Gaziantep merkezli toptan hijyen ürünleri tedariki.</p></div>
      <div><h2>Hızlı Menü</h2>{''.join(link(label,path,extra=f'data-i18n="{key}"') for key,(label,path) in NAV.items())}</div>
      <div><h2>Markalarımız</h2>{''.join(link(name,f'markalar/{brand}/') for brand,name in BRANDS.items())}</div>
      <div><h2>İletişim</h2><address>{ADDRESS}<br><bdi>{PHONE}</bdi><br><bdi>{EMAIL}</bdi><br>{HOURS}</address></div>
      </div><div class="v11-wrap v11-footer-end"><span>© 2026 TİRİL Hygiene. Tüm hakları saklıdır.</span>
      <div>{link('Gizlilik','gizlilik/')}{link('Çerez Politikası','cerez-politikasi/')}</div></div></footer>'''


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


def read_products(pages):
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
                             description=paragraphs[-1], specs=specs, images=images, catalog='e-katalog/#' + category))
    for slug, variant in [('white-flowers', 'Beyaz Çiçekler'), ('rose', 'Gül'), ('remmy', 'Remmy Parfüm')]:
        products.append(dict(route=f'urunler/tiril-{slug}-120/', brand='tiril', category='islak-mendil-120', count=120,
                             name=f'TİRİL {variant} Kokulu Islak Mendil', sku=None, variant=variant,
                             description=f'{variant} kokulu, kapaklı 120 yaprak ıslak mendil.',
                             specs={'Marka': 'TİRİL', 'Yaprak': '120 adet', 'Koku': variant, 'Ambalaj': 'Kapaklı paket'},
                             images=[f'tiril-{slug}-120.jpg'], catalog='markalar/tiril/e-katalog/'))
    return products


def product_cards(products):
    return '<div class="v11-products">' + ''.join(f'''<article class="v11-product" data-product="{p['route'].split('/')[1]}" data-v11-brand="{p['brand']}" data-v11-category="{p['category']}">
      <figure>{link(f'<img src="~/assets/{p["images"][0]}" alt="{escape(p["name"])}" loading="lazy">', p['route'])}</figure>
      <div><h3 data-i18n="product.{p['route'].split('/')[1]}.name">{escape(p['name'])}</h3><p>{p['count']} <span data-i18n="product.sheets">yaprak</span></p>{link('<span data-i18n="product.details">Detayı İncele</span> '+icon('arrow'),p['route'],'v11-button v11-outline v11-small')}</div></article>''' for p in products) + '</div>'


def category_cards():
    cards = [('surface','yuzey-temizlik-havlusu','Yüzey Temizlik<br> Havlusu','Çok amaçlı ve pratik temizlik.'),
             ('wipes','islak-mendil','Islak Mendil','Günlük kullanıma uygun ürünler.')]
    return '<div class="v11-category-grid">' + ''.join(link(f'<h3 data-i18n="category.{slug}.name">{label}</h3><p data-i18n="category.{slug}.description">{desc}</p><span>{icon("arrow")}</span>',f'kategoriler/{slug}/',f'v11-category v11-category-{name}') for name,slug,label,desc in cards) + '</div>'


def home(products):
    advantages = [('shield','Güvenilir Kalite','Ürün bilgilerine kolay erişim.'), ('box','Geniş Ürün Gamı','İhtiyaca uygun seçenekler.'),
                  ('support','Kurumsal Destek','Toptan alımlar için iletişim.'), ('leaf','Sürdürülebilir Yaklaşım','Planlı toptan tedarik.')]
    return f'''<section class="v11-hero"><div class="v11-hero-art" aria-hidden="true"></div><div class="v11-wrap v11-hero-inner">
      <p class="v11-eyebrow">TİRİL | TOPTAN ISLAK MENDİL ÇÖZÜMLERİ</p>
      <h1>Islak mendilde güvenilir<br> toptan çözüm ortağınız</h1>
      <p>Kurumsal müşteriler için geniş ürün gamı, yüksek kalite ve TİRİL güvencesi.</p>
      <div class="v11-actions">{quote()}{link('Ürünleri İncele','urunler/','v11-button v11-outline')}</div></div></section>
      <section class="v11-wrap v11-advantages" aria-label="Kurumsal avantajlar">{''.join(f'<div>{icon(mark)}<div><h2>{title}</h2><p>{desc}</p></div></div>' for mark,title,desc in advantages)}</section>
      <section class="v11-wrap v11-home-section" id="urun-kategorileri"><div class="v11-section-heading"><div><p class="v11-eyebrow">Ürün Kategorileri</p><h2>Ürün Kategorileri</h2><p>Toptan ıslak mendil ürünlerimizi kategorilere göre keşfedin.</p></div>{link('Tüm Kategoriler '+icon('arrow'),'kategoriler/','v11-text-link')}</div>{category_cards()}</section>
      <section class="v11-wrap v11-home-section v11-featured" id="one-cikanlar"><p class="v11-eyebrow">Öne Çıkan Ürünler</p><h2>Öne Çıkan Ürünler</h2><p>Toptan alımlara uygun ürünlerimizi keşfedin.</p>{product_cards([p for p in products if p['brand']=='tiril'])}</section>{offer()}'''


def title_block(title, description='', label=''):
    return f'<div class="v11-page-title">{f"<p class=v11-eyebrow>{label}</p>" if label else ""}<h1>{title}</h1>{f"<p>{description}</p>" if description else ""}</div>'


def listing(products, route='urunler/', category='', brand=''):
    choices = FILTERS if category != 'islak-mendil' else {k:FILTERS[k] for k in ('islak-mendil','islak-mendil-90','islak-mendil-120')}
    filters = ''.join(link(label, route + (f'?kategori={key}' if key else ''), 'v11-button v11-outline v11-small', f'data-v11-filter="{key}" data-i18n="category.{key or "all"}.name"' + (' aria-current="true"' if key==category else '')) for key,label in choices.items() if not brand or not key or any(p['category'].startswith(key) for p in products))
    return f'<div class="v11-filters" aria-label="Ürün kategorileri" data-v11-default="{category}">{filters}</div>{product_cards(products)}'


def brand_page(brand, products):
    title = BRANDS[brand]
    logo = 'tiril-logo.png' if brand == 'tiril' else 'permissive-logo.png'
    selected = [p for p in products if p['brand'] == brand]
    description = 'Beyaz Çiçekler, Gül ve Remmy Parfüm kokulu 120 yaprak ıslak mendil serisi.' if brand == 'tiril' else '90 ve 120 yaprak ıslak mendil ile 100 yaprak yüzey temizlik havlusu serileri.'
    catalog = 'markalar/tiril/e-katalog/' if brand == 'tiril' else 'e-katalog/'
    return f'''<section class="v11-brand-hero"><div class="v11-wrap"><img src="~/assets/{logo}" alt="{title} logosu">
      {title_block(title, description, 'Markalarımız')}<div class="v11-actions">{link('E-Katalog',catalog,'v11-button v11-outline')}{quote()}</div></div></section>
      <section class="v11-wrap v11-page"><h2>{title} Ürünleri</h2>{listing(selected, f'markalar/{brand}/', brand=brand)}</section>{offer()}'''


def tiril_detail(p):
    specs = ''.join(f'<div><dt>{key}</dt><dd>{value}</dd></div>' for key,value in p['specs'].items())
    return f'''<section class="v11-wrap v11-page v11-detail">{link('TİRİL ürünleri','markalar/tiril/','v11-text-link')}
      <div class="v11-detail-grid"><img src="~/assets/{p['images'][0]}" width="3840" height="2773" alt="{p['name']} ambalaj görseli">
      <div>{title_block(p['name'],p['description'],'TİRİL')}<dl>{specs}</dl>
      <div class="v11-actions">{quote()}{link('E-Katalog',p['catalog'],'v11-button v11-outline')}</div></div></div></section>{offer()}'''


def document(source, route, main=None, title=None):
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
    head.append(html.Element('link', rel='stylesheet', href=f'{base}assets/v11.css'))
    head.append(html.Element('script', src=f'{base}assets/v11.js', defer=''))
    if main is not None:
        inner = html.fragment_fromstring(main, create_parent='main')
    if route.startswith('urunler/permissive-'):
        inner.append(html.fragment_fromstring(f'<div class="v11-wrap v11-detail-links">{link("Permissive ürünleri","markalar/permissive/","v11-text-link")}{link("Permissive E-Katalog","e-katalog/","v11-text-link")}</div>'))
    if route == 'e-katalog/':
        inner.insert(0,html.fragment_fromstring(f'<div class="v11-wrap v11-catalog-switch">{link("TİRİL E-Katalog","markalar/tiril/e-katalog/","v11-text-link")}</div>'))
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
    doc.set('class','theme-tril v11')
    result = html.tostring(doc, encoding='unicode', doctype='<!doctype html>')
    return re.sub(r'(href|src)="~/', rf'\1="{base}', result)


def build(pages):
    products = read_products(pages)
    wipes = [p for p in products if p['category'].startswith('islak-mendil-')]
    tiril = [p for p in products if p['brand']=='tiril']
    new = {
        '': ('Anasayfa', home(products)),
        'urunler/': ('Ürün Kataloğu', f'<section class="v11-wrap v11-page">{title_block("Ürün Kataloğu")}{listing(products)}</section>'),
        'kategoriler/': ('Ürün Kategorileri', f'<section class="v11-wrap v11-page">{title_block("Ürün Kategorileri")}{category_cards()}</section>'),
        'kategoriler/islak-mendil/': ('Islak Mendil', f'<section class="v11-wrap v11-page">{title_block("Islak Mendil")}{listing(wipes,"kategoriler/islak-mendil/", "islak-mendil")}</section>'),
        'hakkimizda/': ('Hakkımızda', f'<section class="v11-wrap v11-page">{title_block("Hakkımızda", "Gaziantep merkezli toptan hijyen ürünleri tedariki.", "Kurumsal")}<p>TİRİL ve Permissive koleksiyonlarını, paket seçeneklerini ve ürün detaylarını inceleyin.</p></section>{offer()}'),
        'iletisim/': ('İletişim', f'<section class="v11-wrap v11-page">{title_block("İletişim", "Toptan tedarik ve ürün bilgisi.")}<address>{ADDRESS}<br><bdi>{PHONE}</bdi><br><bdi>{EMAIL}</bdi><br>{HOURS}</address><div class="v11-actions" style="margin-top:1rem">{quote()}</div></section>'),
        'gizlilik/': ('Demo Gizlilik Bilgisi', f'<section class="v11-wrap v11-page">{title_block("Demo Gizlilik Bilgisi","Bu statik önizlemede form gönderimi kapalıdır. Yerel dil önizleme tercihi tarayıcı sekmesinde saklanır.")}</section>'),
        'cerez-politikasi/': ('Demo Çerez Bilgisi', f'<section class="v11-wrap v11-page">{title_block("Demo Çerez Bilgisi","Demo uygulaması çerez yazmaz. Dil önizleme tercihi sekme oturumunda saklanır.")}</section>'),
        'markalar/tiril/e-katalog/': ('TİRİL E-Katalog', f'''<section class="v11-wrap v11-page">{title_block('TİRİL E-Katalog','120 yaprak ıslak mendil serisi')}
              <button class="v11-button v11-outline" title="Kataloğu yazdır veya PDF olarak kaydet" type="button">Yazdır / PDF</button>{product_cards(tiril)}</section>'''),
    }
    for brand,label in BRANDS.items():
        new[f'markalar/{brand}/'] = (label, brand_page(brand, products))
    for p in tiril:
        new[p['route']] = (p['name'], tiril_detail(p))
    for category in ('yuzey-temizlik-havlusu','islak-mendil-90','islak-mendil-120'):
        route = f'kategoriler/{category}/'
        selection = [p for p in products if p['category']==category]
        title = FILTERS[category]
        new[route] = (title,f'<section class="v11-wrap v11-page">{title_block(title)}{product_cards(selection)}{link("Tüm Kategoriler","kategoriler/","v11-text-link")}</section>')
    for route in sorted(pages.keys() | new.keys()):
        title, main = new.get(route, (None,None))
        output = SITE / route / 'index.html'
        output.parent.mkdir(parents=True, exist_ok=True)
        # New nested routes inherit only the V1.0 head; their paths need rebasing.
        source = pages.get(route)
        if source is None:
            prefix = '../' * len(route.strip('/').split('/'))
            source = re.sub(rb'(href|src)="\./assets/', lambda m: m[1]+b'="'+prefix.encode()+b'assets/', pages[''])
        output.write_text(document(source,route,main,title),encoding='utf-8',newline='\n')
    (SITE/'assets'/'products-v11.json').write_text(json.dumps(products,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    return products


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--baseline', type=Path, help='V1.0 site directory. Defaults to the v1.0 Git tag.')
    build(source_files(parser.parse_args().baseline))
