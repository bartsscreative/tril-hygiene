# TİRİL Hygiene V1.1 — QA Raporu

**Yerel teknik doğrulama PASS · Nihai tasarım ve yayın onayı bekliyor · 28 Kasım 2026**

[Yerel önizleme](http://127.0.0.1:4174/tril-hygiene/) · [Mevcut V1.0 canlı demo](https://bartsscreative.github.io/tril-hygiene/)

| Kontrol | Sonuç | Kanıt |
| --- | --- | --- |
| Tasarım referansına tam sadakat | FAIL | HTML/CSS düzeni referansı izliyor. Bağımsız hero dosyası, aynı öne çıkan ürünler ve Futura eksik. Fotoğraf alanları metinsiz referans parçalarıyla, öne çıkanlar onay için verilen üç TİRİL ambalajıyla gösterildi. %30 başlık farkı ilk tasarım ölçüsü olmadan doğrulanamadı. |
| Futura font | FAIL | Lisanslı dosyalar bulunamadı. Outfit/Figtree, Kiril için Arial ve Arapça için Noto Sans Arabic kullanıldı. |
| Orijinal logo | PASS | Yerel TİRİL dosyası ve V1.0 Permissive logosu kullanıldı. Özgün dosyaların SHA-256 karşılaştırması geçti. |
| Markalarımız açılır menüsü | PASS | Tarayıcıda tıklama, ArrowDown, Escape ve odak sırası doğrulandı. Masaüstü hover davranışı işleyici testiyle denetlendi. |
| TİRİL marka sayfası | PASS | Üç TİRİL ürünü, özgün logo, marka tanıtımı, 120’li filtre, teklif ve bağımsız e-katalog. |
| Permissive marka sayfası | PASS | Dokuz Permissive ürünü, özgün logo, marka tanıtımı, kategori filtreleri, teklif ve e-katalog. |
| Marka bazlı ürün ayrımı | PASS | 3 TİRİL ve 9 Permissive rotası. Markaların kart listeleri ve detay başlıkları çapraz doğrulandı. |
| Orijinal ürün görselleri | PASS | V1.0 arşivinden 45 kaynak varlığı ve TİRİL eklerinin üç fotoğrafı SHA-256 ile doğrulandı. |
| Ürün detayları | PASS | 12 çalışır detay rotası. Dokuz Permissive kaydının güncel kaynak adı, SKU, açıklama, teknik bilgi ve görsel referansları eşleşti. |
| Mobil navigasyon | PASS | Menü ve marka alt menüsü dokunma/tıklama ile açıldı. Escape iki düzeyde kapattı. Alt menü marka rotasına götürdü. |
| Responsive uyumluluk | PASS | 1920, 1440, 1366, 1024, 768, 390 ve 360 px. Ana sayfa ve sekiz temsilî alt sayfada 63 genişlik/rota kontrolünde yatay taşma görülmedi. |
| Çok dilli altyapı | PASS | TR, EN, AR, DE, RU, ES seçenekleri ve metin anahtarları denetlendi. Türkçe dışındaki onaylı içerik bekleniyor. |
| Arapça RTL | PASS | AR önizlemesi kök yönünü RTL yapıyor. Ürün detayında RTL ızgara ve Arapça font zinciri doğrulandı. Arapça ve Kiril örnek karakterlerinin glifleri kontrol edildi. |
| Bozuk bağlantılar | PASS | 27 sayfa, 668 sayfa bağlantısı/varlık referansı ve 62 HTTP varlığı Pages alt diziniyle yerelde doğrulandı. |
| Konsol hataları | PASS | İncelenen Chromium akışlarında konsol hata ve uyarısı görülmedi. |
| Demo güvenliği | PASS | Teklif tıklaması demo uyarısını gösterdi. 27 sayfada `noindex, nofollow`, yerel betikler, kapalı ağ ve form gönderimi doğrulandı. |
| V1.0 yedek ve yayın | PASS | `v1.0` ve `main` aynı son V1.0 değişikliğine işaret ediyor. GitHub Pages hâlen V1.0 sunuyor. |
| V1.1 Pages yayını | FAIL | Bartss tasarım onayı bekleniyor. V1.1 yerel geliştirme dalında hazır. |

## Filtre ve ekran kanıtı

Islak Mendil üst kategorisi dokuz kayıt gösterir. 90’lı filtre üç, 120’li filtre altı kayıt verir. 120’lide her marka üç ürünle temsil edilir. Masaüstü ve mobil ana sayfa ile iki marka ekranı kaydedildi. Mobil ve marka görüntüleri görünüm alanı çekimidir.

- [Masaüstü](qa/v1.1/desktop.jpg)
- [Mobil](qa/v1.1/mobile.jpg)
- [TİRİL](qa/v1.1/brand-tiril.jpg)
- [Permissive](qa/v1.1/brand-permissive.jpg)
