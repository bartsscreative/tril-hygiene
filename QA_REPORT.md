# V1.4 kalite güvence raporu

29 Kasım 2026 · Chrome ve Playwright · Yerel GitHub Pages alt dizin önizlemesi

| Kontrol | Sonuç | Kanıt |
| --- | --- | --- |
| Fluid yerleşim ve yatay taşma | PASS | 30 rota × 6 dil × 9 çözünürlükte 1.620 görünüm. Yatay taşma kaydedilmedi. |
| Dört hero ve altı dil | PASS | Her dilde dört sahne, başlık, eylemler ve sahne navigasyonu. Beş dil paketinde 475/475 metin anahtarı. |
| Slider otomatik/manuel geçiş | PASS | 6 sn otomatik ilerleme, manuel düğmeler, pause, odakta durma ve görünürlük değişimi. Sekme görünürlüğü olayı testte simüle edildi. |
| RTL, dokunma ve klavye | PASS | Chrome dokunma olaylarıyla LTR/RTL swipe. Oklar, Home/End ve klavye odak yönetimi. |
| Reduced motion | PASS | Otomatik sahne ilerlemesi kapalı. Manuel kontroller çalışıyor. Yukarı dönüş animasyonsuz. |
| Scroll reveal ve yukarı dönüş | PASS | Ekrana yaklaşan kartların açılması, 400 px görünürlük eşiği ve tıklamayla sayfa başına dönüş kontrol edildi. |
| Hover, active ve sayfa geçişi | PASS | Chrome computed style ile 180 ms hover/active tepkisi ve pageswap olayında native View Transition doğrulandı. |
| Filtreler | PASS | TİRİL üç filtre ve 5 ürün. Permissive dört filtre ve 9 ürün. Genel kategori kesişimleri ve boş durum korundu. |
| Rotalar, galeriler ve ambalajlar | PASS | 30 HTML, 1.139 bağlantı/varlık referansı, 95 HTTP varlığı, 14 ürün galerisi ve 45 arşivli kaynak hash doğrulaması. |
| Dil ve tarayıcı geçmişi | PASS | Dil menüsü, RTL/LTR, doğrudan bağlantı, yeniden yükleme, geri ve ileri. |
| Konsol hataları | PASS | Tarayıcı matrisi ve hedefli işlev turunda hata kaydedilmedi. |
| Demo güvenliği | PASS | 30 rotada noindex, nofollow ve CSP. Form alanları kapalı ve gönderim yok. |
| JavaScript kapalı | PASS | İlk hero ve asıl içerik Chrome’da görünür. |
| Görsel yükleme | PASS | Chrome 390 ve 1440 px için üç WebP adayında toplam 46.132 bayt, 3840 px için 183.342 bayt seçti. İlk iki sahne aynı hero yüksekliğini korudu. Saha ölçümü yapılmadı. |
| Kaynak görsel çözünürlüğü | FAIL | İlk sahne mevcut 1006 × 281 px yerel dosyayı kullanır. Permissive sahnesinin doğal kaynağı 2048 × 768 px. 4K görseller sağlanmadı. |
| Ticari dil onayı | FAIL | V1.3’ten devreden çeviri taslakları ana dil editörü ve müşteri onayı bekliyor. V1.4 sahne ve kontrol metinleri elle eklendi. |

## Çözünürlükler

3840 × 2160, 2560 × 1440, 1920 × 1080, 1440 × 900, 1366 × 768, 1024 × 768, 768 × 1024, 390 × 844 ve 360 × 800. Tarayıcı kanıtları ve V1.3 karşılaştırmaları `qa/v1.4/` altında.

Chrome dışındaki tarayıcılarda native sayfa geçişi doğrulanmadı. Destek bulunmadığında yerel HTML bağlantıları normal gezinme yapar. V1.4 yalnızca localhost üzerinden test edildi.
