"""Compile offline translation drafts and the reviewed glossary into a CSP-safe bundle."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json
import re
import sys

from lxml import html

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / 'site'
LOCALES = ROOT / 'locales'
LANGS = ('en', 'ar', 'de', 'ru', 'es')
LOCKED = re.compile(r'(TİRİL|Permissive|Acar Hijyen Ürünleri|Bartss Creative Studio|Premium Series|\b[A-Z]{2,}-[A-Z0-9-]+\b|[\w.]+@[\w.-]+)')
DYNAMIC = {'Menüyü aç', 'Menüyü kapat', 'Demo modunda iletişim ve yönetim işlemleri kapalı.'}


def strings():
    values = set(DYNAMIC)
    for file in SITE.rglob('index.html'):
        doc = html.document_fromstring(file.read_text(encoding='utf-8'))
        nodes = doc.xpath('//text()[not(ancestor::script or ancestor::style or ancestor::svg or ancestor::select[@data-v11-language] or ancestor::*[@data-current-year])]|//@aria-label|//@alt|//@title|//meta[@name="description"]/@content')
        for node in nodes:
            value = ' '.join(node.split())
            if value and any(c.isalpha() for c in value):
                values.add(value)
    return sorted(values)


def model(runtime, pair, entries):
    import ctranslate2
    import sentencepiece
    folder = runtime / pair
    if not folder.is_dir():
        folder = next(path for path in runtime.glob(f'translate-{pair}-*') if path.is_dir())
    source = sentencepiece.SentencePieceProcessor(model_file=str(folder / 'sentencepiece.model'))
    translator = ctranslate2.Translator(str(folder / 'model'), device='cpu', inter_threads=1, intra_threads=2)
    ids = [source.encode(value, out_type=str) for value in entries]
    results = translator.translate_batch(ids, beam_size=3, max_batch_size=24)
    return [source.decode(row.hypotheses[0]).strip() for row in results]


def draft(runtime, source):
    sys.path.insert(0, str(runtime))
    parts = {key: LOCKED.split(key) for key in source}
    pieces = sorted({word.strip() for key, fields in parts.items()
                     if not key.startswith('Taşlıca Mahallesi')
                     for word in fields[::2] if any(c.isalpha() for c in word)})
    english = model(runtime, 'tr_en', pieces)
    with ThreadPoolExecutor(max_workers=4) as pool:
        translations = dict(zip(LANGS[1:], pool.map(lambda lang: model(runtime, 'en_' + lang, english), LANGS[1:]), strict=True))
    translations['en'] = english
    for lang, results in translations.items():
        replacement = dict(zip(pieces, results, strict=True))
        messages = {}
        for key, fields in parts.items():
            if key.startswith('Taşlıca Mahallesi'):
                messages[key] = key
                continue
            messages[key] = ''.join(re.sub(r'\S(?:[\s\S]*\S)?', lambda m: replacement.get(m[0]) or m[0], field) if i % 2 == 0 else field for i,field in enumerate(fields))
        (LOCALES/f'{lang}.json').write_text(json.dumps(messages, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')


def build(runtime=None):
    LOCALES.mkdir(exist_ok=True)
    source = strings()
    if runtime:
        draft(runtime, source)
    vocabulary = json.loads((LOCALES/'glossary.json').read_text(encoding='utf-8'))
    vocabulary.update(json.loads((LOCALES/'v14.json').read_text(encoding='utf-8')))
    output = {}
    for index,lang in enumerate(LANGS):
        file = LOCALES/f'{lang}.json'
        messages = json.loads(file.read_text(encoding='utf-8')) if file.exists() else {}
        messages.update({key: words[index] for key,words in vocabulary.items()})
        suffixes = {
            ' ambalaj görseli': [' packaging', ' — صورة العبوة', ' – Verpackung', ' — упаковка', ' — envase'],
            ' — açık paket': [' — open pack', ' — العبوة مفتوحة', ' – geöffnete Packung', ' — открытая упаковка', ' — envase abierto'],
            ' — kapalı paket': [' — closed pack', ' — العبوة مغلقة', ' – geschlossene Packung', ' — закрытая упаковка', ' — envase cerrado'],
            ' | TİRİL Hygiene': [' | TİRİL Hygiene'] * len(LANGS),
            ' — TİRİL Hygiene': [' — TİRİL Hygiene'] * len(LANGS),
        }
        for key in source:
            for suffix, localized in suffixes.items():
                if key.endswith(suffix) and (base := key.removesuffix(suffix)) in messages:
                    messages[key] = messages[base] + localized[index]
        missing = [key for key in source if not messages.get(key, '').strip()]
        print(f'{lang}: {len(source)-len(missing)}/{len(source)} strings')
        if missing:
            raise ValueError(f'{lang}: missing translations for {missing}')
        output[lang] = {key: messages[key] for key in source if key in messages}
    (SITE/'assets'/'locales.js').write_text('window.tirilLocales = '+json.dumps(output, ensure_ascii=False, indent=2)+';\n', encoding='utf-8')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--offline-runtime', type=Path)
    build(parser.parse_args().offline_runtime)
