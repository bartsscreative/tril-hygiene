# Görsel varlıklar

- TİRİL ve Permissive için ImageGen ile iki bağımsız, ambalajsız hijyen konsepti üretildi. PNG kaynakları `visual-originals/` altında tutulur. İkisi de doğal 2048 × 768 px çözünürlüktedir ve 2560 × 960 hedefiyle aynı oranı kullanır. Bartss görsel onayı bekleniyor.
- Marka hero görselleri 480, 960, 1440 ve 2048 px WebP adaylarıyla sunulur. Tarayıcı adayları `srcset` ve `sizes` üzerinden seçer.
- İki yüzey havlusu görselinin müşteri PNG'leri birebir korundu. Tam çözünürlüklü kayıpsız WebP'ler çözüldüğünde PNG'lerle piksel düzeyinde eşleşti. 480 ve 960 px sürümler kırpılmadan üretildi. Galeri büyütmede özgün PNG yüklenir.
- Ana sayfa kompozisyonundaki mevcut görsel kullanımı korundu. Eksik görseller için yüksek çözünürlük iddiasında bulunulmadı.

## V1.4 sahne görselleri

| Sahne | Kaynak ve kullanım durumu |
| --- | --- |
| Kurumsal prestij | V1.3 ana sayfasındaki `v11-hero-reference.webp`, 1006 × 281 px, yerel demo varlığı. Yüksek çözünürlüklü bağımsız Bartss görseli bekleniyor. |
| TİRİL 120’li | Müşteri tarafından sağlanan Beyaz Çiçekler, Gül ve Remmy Parfüm özgün 3840 × 2773 JPG’leri. Hero WebP türevleri 480/960/1440 px; renk, yerleşim, oran ve ambalaj içeriği düzenlenmedi. |
| TİRİL 100’lü | Müşteri PNG’lerinden gelen iki V1.3 WebP seti, 480/960 ve özgün genişlik. Detay büyütmede özgün PNG açılır. |
| Permissive | V1.3 yerel inceleme için hazırlanan ImageGen hijyen konsepti. Doğal 2048 × 768 px ve responsive WebP. Bartss onayı bekleniyor. |

4K ekran görüntüleri 3840 × 2160 tarayıcı görünümünü belgeler. Kaynak görsel çözünürlükleri tabloda belirtilen doğal boyutlardır.

## V1.4.2

Ürün ve katalog kaynakları korunarak kalite 92 WebP adayları eklendi. Adaylar kaynak genişliğini geçmez. Galeri büyütme özgün JPG veya PNG dosyasını açar. Üç 120 koleksiyon fotoğrafında doğal 3840 × 2773 JPG kaynağı kullanılır. İlk hero ve kategori görsellerinin daha büyük bağımsız kaynakları bekleniyor. Permissive konseptinin başlangıç kaynağı doğal 2048 × 768. Yeni UHD veya 9:16 kaynak oluşturulmadı. Ayrıntılar IMAGE_QUALITY_REPORT.md dosyasında.
