"""Capture the approved public catalog as static GitHub Pages documents."""
from collections import deque
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from urllib.parse import parse_qs, urljoin, urlsplit
import json
import re
import subprocess

from lxml import html

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / 'site'
SOURCE = 'https://www.acarhijyenurunleri.com/'
PUBLIC = re.compile(r'/(?:urunler(?:/[a-z0-9-]+)?|kategoriler(?:/[a-z0-9-]+)?|e-katalog|hakkimizda|iletisim)?/?$')
ASSET_HOSTS = {'www.acarhijyenurunleri.com', 'acar-hygiene-catalog.lovable.app', 'fonts.googleapis.com', 'fonts.gstatic.com'}
IMAGE_EXTENSIONS = {'.webp', '.png', '.jpg', '.jpeg', '.svg', '.avif', '.gif', '.pdf'}
CSS_URL = re.compile(r'url\(\s*([\'\"]?)([^)\'\"]+)\1\s*\)', re.I)
ASSETS = {}
CSS = {}
BRAND = json.loads((ROOT / 'scripts' / 'brand.json').read_text(encoding='utf-8'))


def fetch(url):
    return subprocess.run(['curl.exe', '--fail', '--silent', '--show-error', '--location', '--retry', '2', '--max-time', '25',
                           '-A', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/133.0.0.0 Safari/537.36', url],
                          check=True, stdout=subprocess.PIPE).stdout


def register(url):
    parts = urlsplit(url)
    if parts.scheme != 'https' or parts.netloc not in ASSET_HOSTS:
        raise ValueError(f'Unreviewed asset origin: {url}')
    name = Path(parts.path).name
    if parts.query or name in ASSETS.values() and ASSETS.get(url) != name:
        name = f'{sha256(url.encode()).hexdigest()[:12]}-{name}'
    ASSETS[url] = name
    return name


def stylesheet(url):
    name = register(url)
    if not name.endswith('.css'):
        name += '.css'
        ASSETS[url] = name
    if url not in CSS:
        def rewrite(match):
            value = match[2].strip()
            if value.startswith(('data:', '#')):
                return match[0]
            return f'url("{register(urljoin(url, value))}")'
        CSS[url] = CSS_URL.sub(rewrite, fetch(url).decode('utf-8')).encode('utf-8')
    return name


def local_page(route):
    return route.strip('/') + '/' if route != '/' else ''


def demo_document(route, original):
    doc = html.document_fromstring(original.decode('utf-8'))
    url = urljoin(SOURCE, route)
    base = '../' * len(route.strip('/').split('/')) if route != '/' else './'
    head = doc.find('head')
    discovered = set()
    summary = {'route': route, 'title': head.findtext('title'), 'headings': [' '.join(h.itertext()) for h in doc.xpath('//main//h1')],
               'forms': len(doc.xpath('//form')), 'main_buttons': [b.get('aria-label') or b.text_content().strip() for b in doc.xpath('//main//button')]}
    for tag in doc.xpath('//script | //iframe | //base | //object | //embed | //link[@rel="modulepreload" or @rel="canonical" or @rel="preconnect" or @rel="dns-prefetch"] | //meta[starts-with(@property,"og:") or starts-with(@name,"twitter:")]'):
        tag.drop_tree()
    for node in doc.iter():
        for attr in list(node.attrib):
            if attr.lower().startswith('on'):
                del node.attrib[attr]
        if node.get('srcset'):
            raise ValueError(f'Unreviewed image srcset on {route}')
        if node.tag == 'link' and node.get('rel') == 'stylesheet':
            node.set('href', f'{base}assets/{stylesheet(urljoin(url, node.get("href")))}')
        elif node.tag == 'img' or (node.tag == 'link' and node.get('as') == 'image'):
            attr = 'src' if node.tag == 'img' else 'href'
            value = node.get(attr)
            if value and not value.startswith('data:'):
                node.set(attr, f'{base}assets/{register(urljoin(url, value))}')
        elif node.tag == 'a' and node.get('href'):
            value = node.get('href')
            if value.startswith('#'):
                continue
            target = urlsplit(urljoin(url, value))
            path = target.path.rstrip('/') or '/'
            if target.netloc == urlsplit(SOURCE).netloc and PUBLIC.fullmatch(path):
                discovered.add(path)
                suffix = (f'?{target.query}' if target.query else '') + (f'#{target.fragment}' if target.fragment else '')
                node.set('href', base + local_page(path) + suffix)
            elif target.netloc in ASSET_HOSTS and Path(target.path).suffix.lower() in IMAGE_EXTENSIONS:
                node.set('href', f'{base}assets/{register(urljoin(url, value))}')
            else:
                node.set('data-demo-disabled', '')
                node.set('aria-disabled', 'true')
                node.set('role', 'link')
                node.set('tabindex', '0')
                for attr in ('href', 'target', 'ping'):
                    node.attrib.pop(attr, None)
        elif node.tag == 'form':
            for attr in ('action', 'method', 'target'):
                node.attrib.pop(attr, None)
            node.set('data-demo-form', '')
        elif node.tag in ('button', 'input'):
            node.attrib.pop('formaction', None)
            if node.get('type') == 'submit':
                node.set('type', 'button')
                node.set('data-demo-submit', '')

    head.insert(2, html.Element('meta', name='robots', content='noindex, nofollow'))
    head.insert(3, html.Element('meta', **{'http-equiv': 'Content-Security-Policy', 'content': "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; connect-src 'none'; form-action 'none'; frame-src 'none'; object-src 'none'; base-uri 'none'"}))
    head.append(html.Element('link', rel='stylesheet', href=f'{base}assets/demo.css?v=1.0'))
    head.append(html.Element('script', src=f'{base}assets/demo.js', defer=''))
    doc.set('data-brand', BRAND['id'])
    doc.set('class', BRAND['themeClass'])
    if BRAND['displayName'] and BRAND['displayName'] != BRAND['sourceName']:
        for node in doc.iter():
            for attr in ('alt', 'aria-label', 'title', 'content'):
                if node.get(attr):
                    node.set(attr, node.get(attr).replace(BRAND['sourceName'], BRAND['displayName']))
            for attr in ('text', 'tail'):
                value = getattr(node, attr)
                if value:
                    setattr(node, attr, value.replace(BRAND['sourceName'], BRAND['displayName']))
    output = SITE / route.strip('/') / 'index.html'
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(html.tostring(doc, encoding='utf-8', doctype='<!doctype html>'))
    return discovered, summary


def annotate_filters():
    product_categories = {}
    for category in sorted((SITE / 'kategoriler').glob('*/index.html')):
        doc = html.document_fromstring(category.read_text(encoding='utf-8'))
        for link in doc.xpath('//main//article//a[contains(@href,"/urunler/")]'):
            product = urlsplit(link.get('href')).path.rstrip('/').split('/')[-1]
            product_categories[product] = category.parent.name

    catalog = SITE / 'urunler' / 'index.html'
    doc = html.document_fromstring(catalog.read_text(encoding='utf-8'))
    for article in doc.xpath('//main//article'):
        link = article.xpath('.//h3/a')[0]
        product = urlsplit(link.get('href')).path.rstrip('/').split('/')[-1]
        article.getparent().set('data-demo-category', product_categories[product])
    filters = doc.xpath('//main//a[contains(@href,"?kategori=")]')
    for link in filters[0].getparent().xpath('./a'):
        category = parse_qs(urlsplit(link.get('href')).query).get('kategori', [''])[0]
        link.set('data-demo-filter', category)
        link.set('aria-pressed', 'false' if category else 'true')
    catalog.write_bytes(html.tostring(doc, encoding='utf-8', doctype='<!doctype html>'))


def save_asset(item):
    url, name = item
    data = CSS[url] if url in CSS else fetch(url)
    (SITE / 'assets' / name).write_bytes(data)
    return {'source': url, 'file': name, 'sha256': sha256(data).hexdigest()}


def main():
    (SITE / 'assets').mkdir(parents=True, exist_ok=True)
    pending = deque(['/'])
    done = set()
    pages = []
    while pending:
        route = pending.popleft()
        if route in done:
            continue
        done.add(route)
        links, summary = demo_document(route, fetch(urljoin(SOURCE, route)))
        pages.append(summary)
        pending.extend(sorted(links - done))
        print(route, flush=True)
    with ThreadPoolExecutor(max_workers=8) as pool:
        assets = list(pool.map(save_asset, ASSETS.items()))
    annotate_filters()
    (ROOT / 'qa' / 'source-inventory.json').write_text(json.dumps({'pages': pages, 'assets': assets}, ensure_ascii=False, indent=2), encoding='utf-8')
    (SITE / '.nojekyll').touch()


if __name__ == '__main__':
    main()
