# V1.1 Tasarım Sistemi

Referans `Toptan Islak Mendil Çözümleri.png` dosyasıdır. Üst bilgi, hero, dört avantaj sütunu, yatay kategori kartları, üç sütunlu ürün şeridi ve koyu teklif bandı HTML ve CSS ile oluşturuldu. Logo özgün şeffaf PNG dosyasıdır ve üzerindeki alt marka satırı da korunur.

| Değişken | Renk |
| --- | --- |
| Primary | `#102F22` |
| Secondary | `#9C4051` |
| Background | `#F7F0E9` |
| Soft Beige | `#EADACB` |
| Text | `#202020` |
| White | `#FFFFFF` |

Masaüstü içerik genişliği 1184 px, üst bilgi ve hero metin alanı 1128 px. Hero başlığı en fazla 35 px. Ana sayfa kategori ve öne çıkan ürün başlıkları 25 px ile son referansa göre ayarlandı. İlk tasarımın ölçü dosyası bulunmadığı için yüzde 30 fark bağımsız olarak ölçülemedi.

Futura Demi/Medium/Book, lisanslı web dosyaları teslim edildiğinde devreye alınabilir. Yerel önizleme geçici olarak Outfit ve Figtree kullanır. Latin Genişletilmiş kapsamı Türkçeyi ve Batı Avrupa dillerini karşılar. Kiril için Arial sistem yedeği, Arapça için yerel Noto Sans Arabic ve RTL yönü tanımlıdır. [Noto Sans Arabic kaynak ve lisans dizini](https://github.com/google/fonts/tree/main/ofl/notosansarabic)

Masaüstü **Markalarımız** menüsü hover, tıklama, ArrowDown ve Escape ile çalışır. 950 px ve altında dokunarak açılan menü kullanılır. 630 px ve altında kategori ve ürünler tek sütuna geçer. Motion, kısa açılır menü, görünürlük ve hover geçişlerinden oluşur. `prefers-reduced-motion` bunları kapatır.

Hero ve kategori fotoğraflarının metinsiz bölümleri referanstan ayrılarak yerel varlık olarak kullanıldı. Üç TİRİL kartında sağlanan ambalaj fotoğrafları CSS ile kadrajlandı. Detay sayfaları tam özgün fotoğrafları sunar.
