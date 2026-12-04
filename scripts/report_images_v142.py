"""Summarize Chrome image boxes and compression candidates for review."""
from collections import defaultdict
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
qa = root / 'qa' / 'v1.4.2'
inventory = json.loads((qa / 'image-inventory.json').read_text())
observed = json.loads((qa / 'image-browser-audit.json').read_text())
uses = defaultdict(set)
for row in observed['results']:
    for item in row['photos'] + row['backgrounds']:
        uses[item['source']].add((row['width'], tuple(item['display']), item['fit'], item.get('selected') or item['source']))

out = """# V1.4.2 görsel kalite raporu

4 Aralık 2026 · Chrome · 30 rota · 3840, 1440 ve 390 px. Dört hero sahnesi ayrı ölçüldü. Görsel kutusu, CSS pikseli cinsinden ölçüldü. Contain kullanılan görseller kutu içinde oranlarını korur. Cover, kompozisyonun mevcut kırpmasını kullanır. Tablodaki sıkıştırma oranı en geniş yeni WebP dosyasının özgün dosyaya boyut oranıdır. Farklı çözünürlüklerdeki oran doğrudan codec karşılaştırması olarak okunmamalıdır.

## Öncelikli kalite bulguları

- Açılış hero görseli 1006 × 281. 4K görünümünde yumuşaklık var. Aynı kompozisyonun bağımsız yüksek çözünürlüklü kaynağı bulunamadı.
- Kategori kaynakları 281 × 111 ve 247 × 112. Büyük kartlarda belirgin yumuşaklık var. Kaynak görseller, oranları ve mevcut cover kadrajı korundu.
- Üç TİRİL 120’li görseli 3840 × 2773 doğal JPG kaynaklarından geliyor. Hero sahnesi yüksek piksel yoğunluğu için bu genişliğe kadar WebP seçebiliyor. Kaynakların oranı UHD 16:9 veya mobil 9:16 değildir.
- TİRİL yüzey havluları V1.3 kaynak PNG’leri ve kayıpsız WebP dizisiyle korunuyor.
- Permissive hijyen görseli 2048 × 768 doğal konsept kaynağından geliyor. Diğer Permissive görsellerinde mevcut JPG kaynakları korundu. WebP sürümleri kaynak görüntüye ölçek ve sıkıştırma uygular.
- Yeni yapay detay, keskinleştirme ve piksel büyütme uygulanmadı. Native 3840 px geniş paket fotoğrafları ile 3840 × 2160 ekran görüntüleri farklı ölçümlerdir. Bağımsız UHD ve mobil art-direction kaynakları sonraki revizyonu bekliyor.
- Aşağıdaki tabloya sığmayan tüm kutular, seçilen adaylar ve rota bilgileri tarayıcı JSON kaydında. Thumbnail, logo, ayrı katalog katmanları ve kapalı galeriler farklı bağlamlarda görünebilir.

## Görsel envanteri

| Dosya | Format ve doğal boyut | Bayt | Gözlenen 4K / 1440 / 390 kutusu | Adaylar | En geniş oran | Kadraj ve örnekleme |
| --- | --- | ---: | --- | --- | --- | --- |
"""
for name, asset in inventory.items():
    variants = asset.get('variants', [])
    boxes = []
    for viewport in (3840,1440,390):
        matching = [r for r in uses[name] if r[0] == viewport]
        box = max((r[1] for r in matching),key=lambda xy:xy[0]*xy[1],default=None)
        boxes.append(f'{box[0]}×{box[1]}' if box and all(box) else '—')
    fit = sorted({r[2] for r in uses[name]})
    potentially_soft = any(
        (r[1][0] > asset['width'] or (r[2]=='cover' and r[1][1] > asset['height']))
        for r in uses[name])
    status = ', '.join(fit) if fit else 'Arşiv / türev / kapalı öğe'
    if potentially_soft:
        status += ' · büyütme veya yumuşaklık riski'
    else:
        status += ' · doğal kaynak sınırı görünür'
    widths = ', '.join(str(x['width']) for x in variants) or 'Mevcut'
    ratio = f"{variants[-1]['bytes']/asset['bytes']:.0%}" if variants else '—'
    out += (f"| `{name}` | {asset['format']} {asset['width']}×{asset['height']} | {asset['bytes']} | "
            f"{' / '.join(boxes)} | {widths} | {ratio} | {status} |\n")
(root / 'IMAGE_QUALITY_REPORT.md').write_text(out,encoding='utf-8')
