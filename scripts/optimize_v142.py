"""Create responsive WebP copies and inventory the source images used by pages."""
import json
from pathlib import Path
from urllib.parse import urlsplit

from lxml import html
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / 'site'
ASSETS = SITE / 'assets'
WIDTHS = (320, 480, 768, 1024, 1440, 1920, 2560, 3840)
FORMATS = {'.jpg', '.jpeg', '.png', '.webp', '.gif', '.svg'}


def describe(file):
    with Image.open(file) as opened:
        source = ImageOps.exif_transpose(opened)
        return {'file': file.name, 'width': source.width, 'height': source.height,
                'format': opened.format, 'bytes': file.stat().st_size}


def encode(file):
    variants = []
    with Image.open(file) as opened:
        image = ImageOps.exif_transpose(opened)
        image = image.convert('RGBA' if 'A' in image.getbands() else 'RGB')
        widths = sorted({w for w in WIDTHS if w < image.width} | {min(image.width, 3840)})
        for width in widths:
            height = round(image.height * width / image.width)
            frame = image if width == image.width else image.resize((width, height), Image.Resampling.LANCZOS)
            target = ASSETS / f'{file.stem}-{file.suffix[1:]}-v142-{width}w.webp'
            frame.save(target, 'WEBP', quality=92, method=5, icc_profile=opened.info.get('icc_profile'))
            with Image.open(target) as check:
                check.load()
                assert check.size == (width, height), target
            variants.append({'file': target.name, 'width': width, 'height': height,
                             'bytes': target.stat().st_size})
    return variants


def build():
    cache = {}
    inventory = {}
    for page in sorted(SITE.rglob('index.html')):
        doc = html.document_fromstring(page.read_text(encoding='utf-8'))
        changed = False
        for image in doc.xpath('//img[(@src or @data-src) and not(ancestor::dialog)]'):
            reference = image.get('src') or image.get('data-src')
            path = urlsplit(reference).path
            if image.get('data-srcset') and Path(path).stem.endswith('-hero-1440w'):
                visual_name = Path(path).name
                source = ASSETS / (Path(path).stem.removesuffix('-hero-1440w') + '.jpg')
                if source not in cache:
                    cache[source] = describe(source), encode(source)
                candidates = [item for item in cache[source][1] if item['width'] > 1440]
                prefix = reference[:-len(visual_name)]
                image.set('data-srcset', image.get('data-srcset') + ''.join(
                    f", {prefix}{item['file']} {item['width']}w" for item in candidates
                    if item['file'] not in image.get('data-srcset')))
                changed = True
                continue
            if not path or urlsplit(reference).scheme or Path(path).suffix.lower() not in {'.jpg', '.jpeg', '.png'}:
                continue
            source = (page.parent / path).resolve()
            if source.parent != ASSETS.resolve() or 'logo' in source.name.lower():
                continue
            if image.get('srcset'):
                continue
            if source not in cache:
                cache[source] = describe(source), encode(source)
            original, candidates = cache[source]
            prefix = reference[:-len(source.name)]
            previous = image.getparent()
            if previous.get('data-gallery-thumb') is not None:
                sizes = '96px'
            elif previous.get('data-gallery-open') is not None:
                sizes = '(max-width: 630px) 88vw, 44vw'
            elif image.xpath('ancestor::*[@id="one-cikanlar"]'):
                sizes = '(max-width: 630px) 83vw, min(28vw, 620px)'
            elif image.xpath('ancestor::article[@data-product]'):
                sizes = '(max-width: 630px) 83vw, 29vw'
            else:
                sizes = '(max-width: 630px) 88vw, 44vw'
            image.set('width', str(original['width']))
            image.set('height', str(original['height']))
            image.set('srcset', ', '.join(f"{prefix}{candidate['file']} {candidate['width']}w" for candidate in candidates))
            image.set('sizes', sizes)
            image.set('decoding', 'async')
            image.set('loading', 'eager' if previous.get('data-gallery-open') is not None else 'lazy')
            changed = True
        if changed:
            page.write_text('<!doctype html>\n' + html.tostring(doc, encoding='unicode').rstrip() + '\n', encoding='utf-8', newline='\n')
    for source in sorted(ASSETS.iterdir()):
        if source.suffix.lower() not in FORMATS or '-v142-' in source.name:
            continue
        record = describe(source)
        existing = [describe(file) for file in ASSETS.glob(f'{source.stem}-{source.suffix[1:]}-v142-*w.webp')]
        if existing:
            record['variants'] = sorted(existing, key=lambda item: item['width'])
        inventory[source.name] = record
    output = ROOT / 'qa' / 'v1.4.2'
    output.mkdir(parents=True, exist_ok=True)
    (output / 'image-inventory.json').write_text(json.dumps(inventory, indent=2), encoding='utf-8')
    print(f'{len(inventory)} sources/previous derivatives, {len(cache)} optimized JPG/PNG sources')


if __name__ == '__main__':
    build()
