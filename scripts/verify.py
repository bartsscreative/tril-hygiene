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
    assert not doc.xpath('//iframe | //object | //embed | //form[@action] | //*[@formaction]'), file
    assert not doc.xpath('//script[not(contains(@src,"/assets/demo.js"))]'), file
    assert not doc.xpath('//a[@data-demo-disabled][@href]'), file
    assert len(doc.xpath('//header//nav/a')) == 6, file
    links = set(doc.xpath('//@href | //@src'))
    links.update(re.findall(r'url\([\"\']?([^\)\"\']+)', ' '.join(doc.xpath('//@style'))))
    for link in links:
        if link.startswith('#'):
            assert doc.xpath('//*[@id=$id]', id=link[1:]), (file, link)
            continue
        parsed = urlsplit(link)
        assert not parsed.netloc and not parsed.scheme and not parsed.path.startswith('/'), (file, link)
        target = (file.parent / parsed.path).resolve()
        assert target.is_relative_to(SITE.resolve()), (file, link)
        assert target.is_file() or (target / 'index.html').is_file(), (file, link)
    return len(links)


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
    assert len(pages) == 18 and assets, (len(pages), len(assets))
    link_count = sum(check_document(file) for file in pages)
    print(f'PASS: {len(pages)} documents, {link_count} document links/assets, noindex and demo CSP')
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
