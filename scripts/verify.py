"""Verify the deployed static catalog against the reviewed local artifacts."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from urllib.request import Request, urlopen
import json
import re

from lxml import html

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / 'site'
INVENTORY = ROOT / 'qa' / 'source-inventory.json'


def public_url(base, file):
    return urljoin(base, file.removesuffix('index.html') if file.endswith('index.html') else file)


def check_document(file):
    doc = html.document_fromstring(file.read_text(encoding='utf-8'))
    assert doc.xpath('//meta[@name="robots"]/@content') == ['noindex, nofollow'], file
    policy = doc.xpath('//meta[@http-equiv="Content-Security-Policy"]/@content')[0]
    assert "connect-src 'none'" in policy and "form-action 'none'" in policy, file
    assert not doc.xpath('//iframe | //object | //embed | //form[@action or @method or @target] | //*[@formaction]'), file
    for form in doc.xpath('//form'):
        assert 'data-demo-form' in form.attrib, file
        assert not form.xpath('.//*[self::input or self::select or self::textarea][not(ancestor::fieldset[@disabled]) or @name]'), file
        assert not form.xpath('.//button[not(@type="button")]'), file
    scripts = doc.xpath('//script/@src')
    assert len(scripts) == len(doc.xpath('//script')) == 6, file
    assert {Path(urlsplit(src).path).name for src in scripts} == {'demo.js', 'v11.js', 'v12.js', 'locales.js', 'i18n.js', 'v14.js'}, file
    assert not doc.xpath('//a[@data-demo-disabled][@href]'), file
    assert len(doc.xpath('//header//nav/a')) == 5, file
    assert len(doc.xpath('//header//*[@id="brand-links"]/a')) == 2, file
    assert doc.xpath('//header//img[contains(@src,"tiril-logo-original.jpg")]') and doc.xpath('//footer//img[contains(@src,"tiril-logo-original.jpg")]'), file
    assert len(doc.xpath('//footer//a[@href="https://www.bartss.com/"]')) == 1, file
    assert not doc.xpath('//@*[starts-with(name(),"on")]'), file
    links = set(doc.xpath('//@href | //@src | //@data-src'))
    for attribute in doc.xpath('//@srcset | //@imagesrcset | //@data-srcset'):
        links.update(candidate.strip().split()[0] for candidate in attribute.split(','))
    links.update(re.findall(r'url\([\"\']?([^\)\"\']+)', ' '.join(doc.xpath('//@style'))))
    for link in links:
        if link == 'https://www.bartss.com/':
            continue
        if link.startswith('#'):
            assert doc.xpath('//*[@id=$id]', id=link[1:]), (file, link)
            continue
        parsed = urlsplit(link)
        assert not parsed.netloc and not parsed.scheme and not parsed.path.startswith('/'), (file, link)
        target = (file.parent / parsed.path).resolve()
        assert target.is_relative_to(SITE.resolve()), (file, link)
        assert target.is_file() or (target / 'index.html').is_file(), (file, link)
        if parsed.fragment:
            target = target / 'index.html' if target.is_dir() else target
            linked_doc = html.document_fromstring(target.read_text(encoding='utf-8'))
            assert linked_doc.xpath('//*[@id=$id]', id=parsed.fragment), (file, link)
    return len(links)


def check_products():
    products = json.loads((SITE / 'assets' / 'products-v11.json').read_text(encoding='utf-8'))
    assert len(products) == 14 and len({product['route'] for product in products}) == 14
    for brand, total in [('tiril', 5), ('permissive', 9)]:
        expected = {p['route'].split('/')[1] for p in products if p['brand'] == brand}
        page = SITE / 'markalar' / brand / 'index.html'
        doc = html.document_fromstring(page.read_text(encoding='utf-8'))
        assert len(expected) == total
        assert set(doc.xpath('//article/@data-product')) == expected, brand
        assert doc.xpath('//article/@data-v11-brand') == [brand] * total, brand
    for product in products:
        page = SITE / product['route'] / 'index.html'
        doc = html.document_fromstring(page.read_text(encoding='utf-8'))
        assert doc.xpath('//main//h1')[0].text_content() == product['name'], page
        assert doc.xpath('//main//*[@data-v12-gallery]'), page
        assert all(brand == product['brand'] for brand in doc.xpath('//main//article/@data-v11-brand')), page
        responsive = product.get('responsive')
        if responsive:
            assert product['status'] == 'draft' and product['sku'] is None, page
            assert product['images'] == [responsive['original']], page
            original = SITE / 'assets' / responsive['original']
            assert sha256(original.read_bytes()).hexdigest() == responsive['original_sha256'], page
            assert doc.xpath('//main//a[@data-gallery-original]/@href')[0].endswith(original.name), page
            assert doc.xpath('//main//a[@data-gallery-original]/img/@srcset'), page
            assert not doc.xpath('//main//dialog/img/@src'), page
            for variant in responsive['variants']:
                asset = SITE / 'assets' / variant['file']
                assert sha256(asset.read_bytes()).hexdigest() == variant['sha256'], asset
        else:
            for image in product['images']:
                assert image in [Path(src).name for src in doc.xpath('//main//img/@src')], (page, image)
    print('PASS: 14 product details, original draft assets and strict brand separation (TIRIL 5, Permissive 9)')


def compare_remote(item):
    file, url = item
    request = Request(url, headers={'User-Agent': 'Tril-Hygiene-QA/1.0'})
    with urlopen(request, timeout=25) as response:
        assert response.status == 200, (url, response.status)
        assert response.geturl() == url, (url, response.geturl())
        assert response.read() == file.read_bytes(), f'Unexpected bytes from {url}'


def main():
    parser = ArgumentParser()
    parser.add_argument('base', help='Site URL, including project prefix and trailing slash')
    base = parser.parse_args().base.rstrip('/') + '/'
    pages = sorted(SITE.rglob('index.html'))
    assets = sorted((SITE / 'assets').iterdir())
    assert len(pages) == 30 and assets, (len(pages), len(assets))
    link_count = sum(check_document(file) for file in pages)
    print(f'PASS: {len(pages)} documents, {link_count} document links/assets, noindex and demo CSP')
    check_products()
    if INVENTORY.exists():
        inventory = json.loads(INVENTORY.read_text(encoding='utf-8'))
        for asset in inventory['assets']:
            assert sha256((SITE / 'assets' / asset['file']).read_bytes()).hexdigest() == asset['sha256'], asset['file']
        print(f"PASS: {len(inventory['assets'])} source asset hashes")
    targets = [(file, public_url(base, file.relative_to(SITE).as_posix())) for file in pages + assets]
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(compare_remote, targets))
    print(f'PASS: {len(pages)} HTTP pages and {len(assets)} HTTP assets match local bytes at {base}')


if __name__ == '__main__':
    main()
