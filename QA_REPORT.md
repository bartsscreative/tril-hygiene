# V1.3 kalite güvence raporu

29 Kasım 2026 · Chrome ve Playwright · Yerel GitHub Pages alt dizin önizlemesi

| Kontrol | Sonuç | Kanıt |
| --- | --- | --- |
| Rotalar ve yerel dosyalar | PASS | 30 HTML, 1.059 bağlantı ve dosya referansı, 84 HTTP varlığı. Yerel HTTP dosyaları diskle birebir eşleşti. |
| Ürün envanteri | PASS | 5 TİRİL, 9 Permissive, 14 detay rotası ve sıkı marka ayrımı. |
| Ambalajlar | PASS | İki özgün PNG için SHA-256 kontrolü, tam boy kayıpsız WebP için piksel eşitliği ve 45 kaynak dosyada hash doğrulaması. |
| Filtreler ve boş durum | PASS | Beş TİRİL filtresi, yüzey kategori ve marka kesişimleri, İspanyolca boş sonuç ve dolu durumda mesajın gizlenmesi. |
| Galeriler | PASS | 14 detayda görsel açma ve Escape. Yeni iki ürün tam boy özgün PNG açıyor, sayfa içi görsel WebP ve contain. |
| E-katalog ve menü | PASS | Eski katalog derin bağlantısı, TİRİL koleksiyonu, klavye ile marka menüsü, mobil açılış ve dil geçmişi. |
| Demo güvenliği | PASS | 30 rotada CSP ve noindex, nofollow. Yedi form alanı devre dışı, gönderim tıklamasında demo mesajı. |
| Öne çıkanlar | PASS | Üç statik yuva. TİRİL 120, TİRİL 100 ve Permissive ürün bağlantıları. |
| Hero görsel entegrasyonu | PASS | İki farklı ambalajsız kompozisyon, TİRİL hero logo tekrarı kaldırıldı. Global ve footer logoları korundu. |
| Hedef hero çözünürlüğü | FAIL | Üretilen kaynaklar doğal 2048 × 768 px. 2560 × 960 px hedefi bekliyor. |
| Görsel yükleme altyapısı | PASS | WebP, boyut tanımları, srcset, önden yüklenen ana hero ve alt görsellerde lazy loading doğrulandı. |
| Görsel aktarım ölçümü | PASS | Chrome Resource Timing ile 390 px görünümde 480w, 1440 px görünümde 960w adayları seçildi. Mobilde marka hero görselleri 7.934 ve 13.664 bayt, ürünler 135.122 ve 145.194 bayt. Saha ölçümü yapılmadı. |
| TİRİL PDF | FAIL | Onaylı PDF sağlanmadı. Beş ürünlük HTML katalog mevcut. |

## Dil ve responsive sonuçları

30 rota × 6 dil × 7 genişlik, toplam 1.260 görünüm. Genişlikler 1920, 1440, 1366, 1024, 768, 390 ve 360 px. Navigasyonun çevrilmiş olduğu, sayfa başlığı, HTML dil ve yönü ile yatay taşma ölçüldü. İlk tam turda beş adet 360 px taşma bulundu. Düzeltilen beş görünüm hedefli Chrome turunda yeniden doğrulandı. Son tam turda 1.260 ölçümde yatay taşma ve konsol hatası kaydedilmedi.

| Dil | Tarayıcı işlevi | Ticari metin onayı |
| --- | --- | --- |
| Türkçe | PASS | Kaynak içerik |
| İngilizce | PASS | FAIL · Ana dil editörü ve müşteri onayı bekleniyor |
| Arapça | PASS · RTL | FAIL · Ana dil editörü ve müşteri onayı bekleniyor |
| Almanca | PASS | FAIL · Ana dil editörü ve müşteri onayı bekleniyor |
| Rusça | PASS | FAIL · Ana dil editörü ve müşteri onayı bekleniyor |
| İspanyolca | PASS | FAIL · Ana dil editörü ve müşteri onayı bekleniyor |

Beş çeviri paketinde 458/458 kaynak dizesi mevcut. Anahtar kapsamı, her metnin dil uzmanı tarafından anlam düzeyinde onaylandığı anlamına gelmez. Chrome kayıtları, ekran görüntüleri ve ambalaj karşılaştırması `qa/v1.3/` içindedir. Yerel V1.3 çalışmasında canlı yayın yapılmadı.
