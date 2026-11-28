# TİRİL Hygiene V1.1

V1.1, V1.0 statik katalog altyapısı üzerinde onaylı görsel referansın kurumsal düzenini uygular. İçerik TİRİL ve Permissive marka sayfalarına ayrılır. GitHub Pages yayını Bartss tasarım onayıyla ilerler.

| Ortam | Adres veya Git referansı |
| --- | --- |
| V1.1 yerel önizleme | [127.0.0.1:4174/tril-hygiene](http://127.0.0.1:4174/tril-hygiene/) |
| Geliştirme dalı | `develop/v1.1` |
| V1.0 yedeği | `v1.0` → `74c1d453e68b3e12508708bfcaa75ede1cbc9349` |
| GitHub deposu | [bartsscreative/tril-hygiene](https://github.com/bartsscreative/tril-hygiene) |
| Mevcut canlı V1.0 | [GitHub Pages](https://bartsscreative.github.io/tril-hygiene/) |
| Ürün kaynağı | [Acar Hijyen kataloğu](https://www.acarhijyenurunleri.com/urunler) |
| Nihai alan adı | `trilhygiene.com` |

`site/` 27 önceden işlenmiş HTML rotası sunar. `scripts/build_v11.py`, V1.0 arşivinden Permissive verisini ve detaylarını alır ve V1.1 ortak arayüzünü oluşturur. `scripts/preview.py` Pages alt dizinini yerelde taklit eder. `scripts/verify.py` rotaları, yerel varlık referanslarını, ürün sahipliğini ve demo güvenliğini denetler.

Altı dil kodu, arayüz metni anahtarları ve Arapça RTL düzeni hazırdır. Türkçe dışındaki içerikler onaylı çeviri bekler. Yerel dil seçimi `?lang=ar` gibi bir sorgu ile açılabilir. Demo seçimini tarayıcı sekmesinde saklar.

Futura, bağımsız hero dosyası, marka sınıflaması ve politika metinlerine ilişkin teslim açıkları [MISSING_ASSETS.md](MISSING_ASSETS.md) dosyasındadır. Yedi ekran genişliği ve gezinti kontrolleri [QA_REPORT.md](QA_REPORT.md) dosyasındadır.

[Tasarım sistemi](DESIGN_SYSTEM.md) · [Ürün envanteri](PRODUCT_INVENTORY.md) · [Marka eşlemesi](BRAND_MAPPING.md) · [Değişiklik kaydı](CHANGELOG.md)
