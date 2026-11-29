# V1.2.1 Tasarım Sistemi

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

Bartss onaylı yazı tipleri Outfit ve Figtree’dir. V1.2’deki ağırlıklar, yerel font dosyaları ve OFL lisansları V1.2.1’de korunur. Latin Genişletilmiş kapsamı Türkçeyi ve Batı Avrupa dillerini karşılar. Kiril için Arial sistem yedeği, Arapça için yerel Noto Sans Arabic ve RTL yönü tanımlıdır. [Noto Sans Arabic kaynak ve lisans dizini](https://github.com/google/fonts/tree/main/ofl/notosansarabic)

Masaüstü **Markalarımız** menüsü hover, tıklama, ArrowDown ve Escape ile çalışır. 950 px ve altında dokunarak açılan menü kullanılır. Dikey katalog kartları masaüstünde üç, tablette iki, 630 px ve altında tek sütundur. Görseller `object-fit: contain` ile gösterilir. Buton ve mobil menü geçişleri 210 ms, açılış geçişi 245 ms. `prefers-reduced-motion` hareketleri kapatır.

Ana sayfa hero ve kategori görselleri referansın metinsiz bölümlerinden gelir. Öne çıkan yatay kartlar mevcut görsel kadrajını yaklaşık yüzde 15 büyütür. Marka hero alanları mevcut marka fotoğraflarını kullanır. Detay galerileri tam özgün fotoğrafları ve birden fazla görselde küçük resimleri sunar.

## V1.3

V1.2.1 renkleri, başlık ölçeği, Outfit, Figtree ve Noto Sans Arabic korunur. TİRİL marka hero alanının logo tekrarı kaldırıldı. İki marka aynı hero oranını ve buton sistemini kullanır. Arapça metin ve yön oklarına RTL uygulanır. Fotoğraflar ve logolar kaynak yönünü korur.

## V1.4 geniş ekran yerleşimi

Ortak `.v11-wrap` kapsayıcısı 1366–1440 px’de %92, 1920 px’de %90, 2560 px’de yaklaşık %88, 3840 px’de %85 genişliktedir. Bant arka planları ekranın tamamına uzanır. Grid hücreleri `minmax(0, …)`, yatay boşluklar ve hero yüksekliği `clamp()` ile yönetilir. Detay sayfaları iki sütunlu yapıyı korur. Metin ölçüsü, paket görsel oranları, Outfit/Figtree/Noto Sans Arabic, kurumsal renkler ve özgün logolar korunur.

## V1.4.1 ana sayfa katalog alanları

Kurumsal avantaj bandı geniş ekranda 120 px hedefiyle hizalanır. Kategori kartları 320–350 px yüksekliğinde iki sütun olarak kalır. Öne çıkan ürünlerde üç sütunlu, üstte eşit görsel alanı ve altta ürün bilgileri olan katalog kartları kullanılır. Ambalajlar orta hizalı ve contain ile gösterilir.

Hero altındaki akışta bölüm aralıkları 34–76 px, başlık ve kart arası boşluklar 18–30 px, kart aralıkları 14–28 px ölçeğinde düzenlenir. Masaüstü başlık boyutları korunur. Telefonda kartlar tek sütuna iner. RTL için kategori görselinin konumu ve metin geçişi mantıksal yönde değişir. Hareket efektleri reduced motion tercihine uyar.
