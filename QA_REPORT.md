# TİRİL Hygiene V1.2 — QA Raporu

**Yerel kabul testleri PASS · Bartss tasarım ve yayın onayı bekleniyor · 28 Kasım 2026**

[Localhost](http://127.0.0.1:4175/tril-hygiene/) · [28 rotanın ekran görüntüleri](qa/v1.2/INDEX.md) · [196 genişlik ölçümü](qa/v1.2/responsive.json)

| Kontrol | Sonuç | Kanıt |
| --- | --- | --- |
| Ana sayfa kompozisyonu | PASS | V1.1 bölüm sırası ve başlık ölçüleri korundu. Hero ağırlığı 600, öne çıkan görsel ölçeği yaklaşık yüzde 15 daha büyük. Görsel geçişleri yumuşatıldı. |
| Marka hero ve ürün kartları | PASS | TİRİL masaüstü hero yüksekliği 370 px. İki marka özgün logolarını kullanıyor. Masaüstünde üç, tablette iki ve mobilde bir sütun. Ürün görselleri `contain` ile gösteriliyor. |
| Özgün logo ve Bartss imzası | PASS | `Tiril Logo.jpg` ile yerel varlığın SHA-256 değeri eşleşti. Header ve footer aynı dosyayı kullanıyor. Dinamik yıl ve Bartss bağlantısı doğrulandı. Bartss hedefi HTTP 200 döndü. |
| Ürün detayları ve galeri | PASS | On iki rota ve aynı markaya ait ilgili ürünler. Tarayıcıda küçük resim, büyütme, ok tuşuyla geçiş, Escape ve odak dönüşü doğrulandı. |
| Kategoriler ve birleşik filtreler | PASS | Ana ve alt kategori rotaları korundu. Islak Mendil filtresinde TİRİL 3, TİRİL + 90’lı 0, Permissive + 90’lı 3 ve Permissive + 120’li 3 sonuç verdi. |
| E-katalog ayrımı ve yazdırma | PASS | İki marka kartı ve ayrı alt rotaları. Eski `#islak-mendil-90` bağlantısı yeni Permissive alt rotasına ulaştı. İki yazdırma kontrolü `window.print()` çağrısıyla test edildi. |
| Kurumsal içerik | PASS | Firma bilgileri kaynakla karşılaştırıldı. Yeni kurumsal değerler müşteri onayı bekleyen taslak olarak işaretlendi. |
| İletişim ve demo formu | PASS | İki sütun ve yedi kapalı giriş alanı. Gönderim düğmesi demo uyarısını gösterdi. Alan adları ve gönderim hedefi boş. `form-action 'none'` ve `connect-src 'none'` etkin. |
| Mobil menü ve dil seçimi | PASS | TİRİL, Permissive sırası, alt menü ve iki seviyede Escape doğrulandı. Altı dil seçeneği ve Arapça RTL çalışıyor. |
| Responsive | PASS | 28 rotanın her biri 1920, 1440, 1366, 1024, 768, 390 ve 360 px genişlikte ölçüldü. 196 ölçümde yatay taşma görülmedi ve site footer’ı ekranın altına ulaştı. |
| Bağlantılar ve konsol | PASS | 864 belge içi varlık ve bağlantı referansı doğrulandı. 28 sayfa ve 65 HTTP varlığı yerel dosyalarla eşleşti. İncelenen Chromium akışlarında hata veya uyarı görülmedi. |
| Ekran görüntüleri | PASS | 28 rota için masaüstü ve mobil olmak üzere 56 JPEG. Görünür görseller yüklendikten sonra alındı. Görünüm alanları 1440 × 900 ve 390 × 844. |
| Demo güvenliği | PASS | 28 rotada `noindex, nofollow`, yerel betikler, devre dışı gönderim ve kısıtlı ağ ilkesi doğrulandı. 45 önceki kaynak varlığı özgün hash değerleriyle eşleşti. |
| Lisanslı Futura | FAIL | Onaylı web fontu bekleniyor. V1.1 geçici fontları kullanılıyor. |
| Onaylı konum bağlantısı ve indirilebilir PDF’ler | FAIL | Onaylı konum URL’si veya indirilebilir katalog PDF’si bulunmadı. Ayrıntılar [MISSING_ASSETS.md](MISSING_ASSETS.md) dosyasındadır. |
| Git yedek ve canlı sürüm | PASS | `v1.1` etiketi `2066f04` değişikliğini işaret ediyor. GitHub Pages salt okunur kontrolde V1.0 sunuyor. |
| V1.2 yayın onayı | FAIL | Bartss tasarım onayı bekleniyor. İnceleme localhost üzerinde. |

Yazdırma denetimi tarayıcı işlevinin çağrısını doğruladı. İşletim sistemi yazdırma penceresinden dosya üretilmedi. Ekran görüntüleri tarayıcının görünüm alanını gösterir.
