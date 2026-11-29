"""Build lossless package WebP copies and explicitly approved editorial renditions."""
from hashlib import sha256
from pathlib import Path
import json
import shutil

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'site' / 'assets'
PLAN_FILE = ROOT / 'scripts' / 'visual_assets.json'
SURFACE_PRODUCTS = {
    'tiril-fresh-surface-cleaning-100': ('Ferah', '6830ede9b3c0dd66bc6a7b20098571aba4ba633eb7bcb76e28746e274e301311'),
    'tiril-cherry-blossom-surface-cleaning-100': ('Kiraz Çiçeği', 'fbccaabb7a27d7c19417e1d8f80c6ec9e910abd4304d44aa197dd54257dcf797'),
}
CARD_SIZES = '(max-width: 630px) calc(100vw - 58px), (max-width: 950px) 46vw, 30vw'
DETAIL_SIZES = '(max-width: 630px) calc(100vw - 64px), 46vw'


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def renditions(source, slug, widths, *, lossless, destination=ASSETS, maximum=None):
    with Image.open(source) as image:
        image.load()
        pixels = image.convert('RGBA' if 'A' in image.getbands() else 'RGB')
        native_width, native_height = pixels.size
        variants = []
        icc = image.info.get('icc_profile')
        largest = min(native_width, maximum) if maximum else native_width
        for width in sorted({min(w, largest) for w in widths} | {largest}):
            full = width == native_width
            filename = f'{slug}.webp' if full else f'{slug}-{width}w.webp'
            target = destination / filename
            expected = pixels if full else pixels.resize((width, round(native_height * width / native_width)), Image.Resampling.LANCZOS)
            if full and source.suffix.lower() == '.webp':
                if source.resolve() != target.resolve():
                    shutil.copyfile(source, target)
            else:
                expected.save(target, 'WEBP', lossless=lossless, quality=88, method=6, icc_profile=icc, exact=True)
            with Image.open(target) as decoded:
                assert decoded.size == expected.size, target
                if lossless:
                    assert decoded.convert(expected.mode).tobytes() == expected.tobytes(), target
            variants.append({'file': filename,'width': width,'height': expected.height,'bytes': target.stat().st_size,'sha256': digest(target)})
        return {'src': variants[-1]['file'],'width': native_width,'height': native_height,'variants': variants}


def prepare(config, sources):
    products = {}
    for slug, (_, expected_hash) in SURFACE_PRODUCTS.items():
        original = ASSETS / f'{slug}.png'
        if digest(original) != expected_hash:
            raise ValueError(f'Original package checksum changed: {original.name}')
        products[slug] = renditions(original, slug, (480, 960), lossless=True)
        products[slug].update(original=original.name, original_sha256=expected_hash, original_bytes=original.stat().st_size)

    slots = {}
    for key, rule in config['slots'].items():
        if not rule['approved'] and not rule.get('preview'):
            continue
        source = sources / f'{key}.webp' if rule['approved'] else ROOT/'visual-originals'/f'{key}.png'
        expected_format, dimensions = ('WEBP', rule['dimensions']) if rule['approved'] else ('PNG', rule['preview'])
        with Image.open(source) as image:
            if image.format != expected_format or list(image.size) != dimensions:
                raise ValueError(f'{source} requires {expected_format} at {dimensions}')
        slots[key] = renditions(source, key, rule['widths'], lossless=False)
    return products, slots


def srcset(asset):
    return ', '.join(f'~/assets/{item["file"]} {item["width"]}w' for item in asset['variants'])


def read_plan():
    return json.loads(PLAN_FILE.read_text(encoding='utf-8'))
