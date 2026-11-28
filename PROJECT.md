# TİRİL Hygiene V1.2

V1.2, V1.1 ana sayfa kompozisyonunu koruyarak marka, kategori, ürün, katalog, kurumsal ve iletişim sayfalarını ortak tasarım sistemine taşır. GitHub Pages yayını için Bartss tasarım onayı bekleniyor.

| Ortam | Adres veya Git referansı |
| --- | --- |
| V1.2 yerel önizleme | [127.0.0.1:4175/tril-hygiene](http://127.0.0.1:4175/tril-hygiene/) |
| Geliştirme dalı | `develop/v1.2` |
| V1.1 yedeği | `v1.1` → `2066f04eb5242d6ed3b9e889adc996dbed1fa4dc` |
| GitHub deposu | [bartsscreative/tril-hygiene](https://github.com/bartsscreative/tril-hygiene) |
| Mevcut canlı sürüm | [V1.0 GitHub Pages](https://bartsscreative.github.io/tril-hygiene/) |
| Firma bilgileri | [Acar Hijyen Hakkımızda](https://www.acarhijyenurunleri.com/hakkimizda) · [İletişim](https://www.acarhijyenurunleri.com/iletisim) |

`site/` 28 statik HTML rotası sunar. V1.1’deki 27 rota ve 12 ürün detayı korundu. Yeni `/markalar/permissive/e-katalog/` rotası mevcut Permissive web kataloğunu barındırır. Eski katalog bölüm bağlantıları uygun bölüme yönlenir.

`scripts/build_v12.py`, V1.0 kaynak arşivinden ve mevcut marka varlıklarından çıktıyı oluşturur. `scripts/preview.py --port 4175` localhost önizlemesini başlatır. `scripts/verify.py` HTTP dosyalarını, bağlantıları, ürün sahipliğini ve demo güvenliğini denetler.

[Tasarım sistemi](DESIGN_SYSTEM.md) · [V1.1–V1.2 karşılaştırması](DESIGN_COMPARISON.md) · [Ürün envanteri](PRODUCT_INVENTORY.md) · [Eksik varlıklar](MISSING_ASSETS.md) · [QA raporu](QA_REPORT.md) · [Değişiklik kaydı](CHANGELOG.md)
