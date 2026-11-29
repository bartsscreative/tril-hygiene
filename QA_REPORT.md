# V1.4.1 kalite güvence raporu

29 Kasım 2026 · Yerel Chrome / Playwright · V1.4 karşılaştırma kopyası sürüm ZIP arşivinden açıldı.

## 1440 × 900 Türkçe ana sayfa ölçümleri

| Ölçüm | V1.4 | V1.4.1 |
| --- | ---: | ---: |
| Hero yüksekliği | 664 px | 664 px |
| Kurumsal avantajlar bandı | 73 px | 120 px |
| Kategori kartı | 112 px | 331 px |
| Öne çıkan ürün kartı | 104 px | 330 px |
| Öne çıkan ürün görsel alanı | 84 px | 230 px |
| Kategoriler ve öne çıkanlar arası | 22 px | 72 px |
| Teklif bandı öncesi | 14 px | 72 px |

## PASS / FAIL

| Kontrol | Sonuç | Kanıt |
| --- | --- | --- |
| Responsive yerleşim | PASS | 3840×2160, 2560×1440, 1920×1080, 1440×900, 1366×768, 1024×768, 768×1024, 390×844 ve 360×800. Altı dilde toplam 54 ana sayfa görünümü. |
| Kart geometrisi | PASS | Türkçede masaüstü kategoriler 320–350 px, üç ürün kartı eşit ve 330 px, görsel alanı 230 px. Bazı uzun yabancı dil adlarında kartlar satıra uyum için 345 px seviyesine çıktı. |
| Tipografi ve RTL | PASS | Üç başlık ölçüsü karşılaştırma sürümüyle eşleşti. Mobilde tek sütun. Arapça yönü ve kategori görsel yerleşimi incelendi. |
| Ambalajlar ve hero | PASS | Ürün görsel kaynakları eşleşti, üç fotoğrafta contain doğrulandı. Türkçe hero ölçüleri dokuz çözünürlükte eşleşti. Hero, header ve footer HTML; 29 alt sayfa; 75 görsel ve font dosyası V1.4 arşiviyle eşleşti. |
| Hareket ve erişilebilirlik | PASS | Slider, otomatik duraklatma, klavye, swipe, scroll reveal, Back to Top ve reduced motion için V1.4 işlev testleri yeniden çalıştırıldı. |
| Konsol ve taşma | PASS | Son ana sayfa turunda yatay taşma ve konsol hatası kaydedilmedi. |
| Rotalar ve güvenlik | PASS | 30 belge, 1.139 bağlantı ve dosya referansı, 95 HTTP varlığı, 14 ürün detayı ve 45 özgün kaynak hash kontrolü. CSP, noindex/nofollow ve kapalı demo formu doğrulandı. |
| Yeni yüksek çözünürlüklü görseller | Sonraki revizyon | Bu revizyonda mevcut hero ve kategori görselleri korundu. Bartss kaynakları sonraki revizyon için bekleniyor. |

Ekran görüntüleri ve ölçüm kayıtları `qa/v1.4.1/` altında. Yayın yapılmadı.
