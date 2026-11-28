# V1.2 Tasarım Sistemi

Ana sayfa, `Toptan Islak Mendil Çözümleri.png` referansının V1.1 kompozisyonunu korur. Header, footer ve TİRİL marka alanı `Tiril Logo.jpg` dosyasını özgün 4984 × 1857 oranında gösterir. Permissive kendi logosunu kullanır.

| Değişken | Renk |
| --- | --- |
| Primary | `#102F22` |
| Secondary | `#9C4051` |
| Background | `#F7F0E9` |
| Soft Beige | `#EADACB` |
| Text | `#202020` |
| White | `#FFFFFF` |

Masaüstü içerik genişliği 1184 px, üst bilgi ve ana sayfa hero metin alanı 1128 px. Ana sayfa hero başlığı en fazla 35 px ve 600 ağırlıkta. Kategori ve öne çıkan ürün başlıkları 25 px. Ürün detay başlığı en fazla 34 px. Alt sayfalarda 14 px panel köşesi ve ekran genişliğine göre 16–30 px ızgara boşluğu kullanılır.

Futura Demi/Medium/Book, lisanslı web dosyaları teslim edildiğinde devreye alınabilir. Yerel önizleme geçici olarak Outfit ve Figtree kullanır. Latin Genişletilmiş kapsamı Türkçeyi ve Batı Avrupa dillerini karşılar. Kiril için Arial sistem yedeği, Arapça için yerel Noto Sans Arabic ve RTL yönü tanımlıdır. [Noto Sans Arabic kaynak ve lisans dizini](https://github.com/google/fonts/tree/main/ofl/notosansarabic)

Masaüstü **Markalarımız** menüsü hover, tıklama, ArrowDown ve Escape ile çalışır. 950 px ve altında dokunarak açılan menü kullanılır. Dikey katalog kartları masaüstünde üç, tablette iki, 630 px ve altında tek sütundur. Görseller `object-fit: contain` ile gösterilir. Buton ve mobil menü geçişleri 210 ms, açılış geçişi 245 ms. `prefers-reduced-motion` hareketleri kapatır.

Ana sayfa hero ve kategori görselleri referansın metinsiz bölümlerinden gelir. Öne çıkan yatay kartlar mevcut görsel kadrajını yaklaşık yüzde 15 büyütür. Marka hero alanları mevcut marka fotoğraflarını kullanır. Detay galerileri tam özgün fotoğrafları ve birden fazla görselde küçük resimleri sunar.
