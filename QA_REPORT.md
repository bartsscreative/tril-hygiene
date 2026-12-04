# V1.4.2 kalite güvence raporu

4 Aralık 2026 · Chrome / Playwright · Müşteri demosu

| Kontrol | Sonuç | Kanıt |
| --- | --- | --- |
| Rotalar, varlıklar ve güvenlik | PASS | Yerelde 30 HTML, 1.814 bağlantı ve dosya referansı, 227 HTTP varlığı. CSP, noindex, nofollow ve kapalı demo formu. |
| 14 ürün ve özgün dosyalar | PASS | TİRİL 5, Permissive 9. 45 kaynak hash kontrolü. Galeri büyütmede özgün dosya yolu korunur. |
| Görsel kaynak sınırları | PASS | WebP adaylarında kaynak boyutuna uyulur. 3840 × 2773 üç TİRİL JPG örneğinde tam boy WebP, özgün baytların yaklaşık %18–21’i. PSNR 43,46–45,69 dB. %100 inceleme örnekleri arşivde. |
| Yerel Chrome regresyonu | PASS | 30 rota × 6 dil × 9 çözünürlük, 1.620 görünüm. Sıfır yatay taşma ve konsol hatası. On işlev grubu geçti. |
| Görsel tarayıcı denetimi | PASS | 99 rota, çözünürlük ve sahne kaydı. Görünür görsel yükleme hatası yok. |
| HiDPI seçimi | PASS | 3840 px ve DPR 2 görünümünde üç TİRİL 120 fotoğrafında 2560 px WebP adayları seçildi. |
| Yeni UHD/9:16 ve kategori kaynakları | Bekliyor | Açılış ve iki kategori görseli mevcut WEBP dosyalarıyla korunur. Kaynak hedefleri için yeni Bartss görüntüleri beklenir. |

Ekran görüntüleri, dosya envanteri ve tarayıcı ölçümleri `qa/v1.4.2/` içindedir. Sayfa kaynakları yalnızca mevcut GitHub Actions iş akışıyla dağıtılır. Görsellerin doğal çözünürlükleri IMAGE_QUALITY_REPORT.md dosyasında.
