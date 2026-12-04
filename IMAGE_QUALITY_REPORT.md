# V1.4.2 görsel kalite raporu

4 Aralık 2026 · Chrome · 30 rota · 3840, 1440 ve 390 px. Dört hero sahnesi ayrı ölçüldü. Görsel kutusu, CSS pikseli cinsinden ölçüldü. Contain kullanılan görseller kutu içinde oranlarını korur. Cover, kompozisyonun mevcut kırpmasını kullanır. Tablodaki sıkıştırma oranı en geniş yeni WebP dosyasının özgün dosyaya boyut oranıdır. Farklı çözünürlüklerdeki oran doğrudan codec karşılaştırması olarak okunmamalıdır.

## Öncelikli kalite bulguları

- Açılış hero görseli 1006 × 281. 4K görünümünde yumuşaklık var. Aynı kompozisyonun bağımsız yüksek çözünürlüklü kaynağı bulunamadı.
- Kategori kaynakları 281 × 111 ve 247 × 112. Büyük kartlarda belirgin yumuşaklık var. Kaynak görseller, oranları ve mevcut cover kadrajı korundu.
- Üç TİRİL 120’li görseli 3840 × 2773 doğal JPG kaynaklarından geliyor. Hero sahnesi yüksek piksel yoğunluğu için bu genişliğe kadar WebP seçebiliyor. Kaynakların oranı UHD 16:9 veya mobil 9:16 değildir.
- TİRİL yüzey havluları V1.3 kaynak PNG’leri ve kayıpsız WebP dizisiyle korunuyor.
- Permissive hijyen görseli 2048 × 768 doğal konsept kaynağından geliyor. Diğer Permissive görsellerinde mevcut JPG kaynakları korundu. WebP sürümleri kaynak görüntüye ölçek ve sıkıştırma uygular.
- Yeni yapay detay, keskinleştirme ve piksel büyütme uygulanmadı. Native 3840 px geniş paket fotoğrafları ile 3840 × 2160 ekran görüntüleri farklı ölçümlerdir. Bağımsız UHD ve mobil art-direction kaynakları sonraki revizyonu bekliyor.
- Aşağıdaki tabloya sığmayan tüm kutular, seçilen adaylar ve rota bilgileri tarayıcı JSON kaydında. Thumbnail, logo, ayrı katalog katmanları ve kapalı galeriler farklı bağlamlarda görünebilir.

## Görsel envanteri

| Dosya | Format ve doğal boyut | Bayt | Gözlenen 4K / 1440 / 390 kutusu | Adaylar | En geniş oran | Kadraj ve örnekleme |
| --- | --- | ---: | --- | --- | --- | --- |
| `acar-logo-Bcf9RFS2.png` | PNG 900×491 | 19972 | — / — / — | Mevcut | — | Arşiv / türev / kapalı öğe · doğal kaynak sınırı görünür |
| `chamomile-120-open.jpg` | JPEG 896×1195 | 180535 | 384×512 / 384×512 / 147×196 | 320, 480, 768, 896 | 94% | contain · doğal kaynak sınırı görünür |
| `chamomile-120.jpg` | JPEG 896×1195 | 188420 | 1584×1250 / 604×473 / 326×252 | 320, 480, 768, 896 | 98% | contain · büyütme veya yumuşaklık riski |
| `chamomile-90-open-updated.jpg` | JPEG 896×1195 | 730529 | 384×512 / 384×512 / 147×196 | 320, 480, 768, 896 | 25% | contain · doğal kaynak sınırı görünür |
| `chamomile-90-print-open.jpg` | JPEG 896×1195 | 730529 | — / — / — | 320, 480, 768, 896 | 25% | Arşiv / türev / kapalı öğe · doğal kaynak sınırı görünür |
| `chamomile-90.jpg` | JPEG 896×1195 | 303786 | 1584×1250 / 604×473 / 326×252 | 320, 480, 768, 896 | 61% | contain · büyütme veya yumuşaklık riski |
| `hero-permissive-1440w.webp` | WEBP 1440×540 | 79430 | — / — / — | Mevcut | — | Arşiv / türev / kapalı öğe · doğal kaynak sınırı görünür |
| `hero-permissive-480w.webp` | WEBP 480×180 | 13664 | — / — / — | Mevcut | — | Arşiv / türev / kapalı öğe · doğal kaynak sınırı görünür |
| `hero-permissive-960w.webp` | WEBP 960×360 | 40464 | — / — / — | Mevcut | — | Arşiv / türev / kapalı öğe · doğal kaynak sınırı görünür |
| `hero-permissive.webp` | WEBP 2048×768 | 138410 | 2056×1145 / 818×477 / 358×207 | Mevcut | — | cover · büyütme veya yumuşaklık riski |
| `hero-tiril-1440w.webp` | WEBP 1440×540 | 41260 | — / — / — | Mevcut | — | Arşiv / türev / kapalı öğe · doğal kaynak sınırı görünür |
| `hero-tiril-480w.webp` | WEBP 480×180 | 7934 | — / — / — | Mevcut | — | Arşiv / türev / kapalı öğe · doğal kaynak sınırı görünür |
| `hero-tiril-960w.webp` | WEBP 960×360 | 21386 | — / — / — | Mevcut | — | Arşiv / türev / kapalı öğe · doğal kaynak sınırı görünür |
| `hero-tiril.webp` | WEBP 2048×768 | 71592 | 1952×740 / 777×374 / 358×191 | Mevcut | — | cover · doğal kaynak sınırı görünür |
| `lavender-120-open.jpg` | JPEG 896×1195 | 208483 | 384×512 / 384×512 / 147×196 | 320, 480, 768, 896 | 91% | contain · doğal kaynak sınırı görünür |
| `lavender-120.jpg` | JPEG 896×1195 | 198313 | 1584×1250 / 604×473 / 326×252 | 320, 480, 768, 896 | 103% | contain · büyütme veya yumuşaklık riski |
| `lavender-90-open-updated.jpg` | JPEG 896×1195 | 758178 | 384×512 / 384×512 / 147×196 | 320, 480, 768, 896 | 27% | contain · doğal kaynak sınırı görünür |
| `lavender-90-print-open.jpg` | JPEG 896×1195 | 758178 | — / — / — | 320, 480, 768, 896 | 27% | Arşiv / türev / kapalı öğe · doğal kaynak sınırı görünür |
| `lavender-90.jpg` | JPEG 896×1195 | 253697 | 1584×1250 / 604×473 / 326×252 | 320, 480, 768, 896 | 79% | contain · büyütme veya yumuşaklık riski |
| `lavender-surface-100-open.jpg` | JPEG 896×1195 | 180191 | 384×512 / 384×512 / 147×196 | 320, 480, 768, 896 | 90% | contain · doğal kaynak sınırı görünür |
| `lavender-surface-100.jpg` | JPEG 896×1195 | 184768 | 1584×1250 / 604×473 / 326×252 | 320, 480, 768, 896 | 93% | contain · büyütme veya yumuşaklık riski |
| `lemon-surface-100-open.jpg` | JPEG 896×1195 | 171850 | 384×512 / 384×512 / 147×196 | 320, 480, 768, 896 | 82% | contain · doğal kaynak sınırı görünür |
| `lemon-surface-100.jpg` | JPEG 896×1195 | 175148 | 1584×1250 / 604×473 / 326×252 | 320, 480, 768, 896 | 89% | contain · büyütme veya yumuşaklık riski |
| `multipurpose-floral-surface-100-open.jpg` | JPEG 896×1195 | 114368 | 384×512 / 384×512 / 147×196 | 320, 480, 768, 896 | 110% | contain · doğal kaynak sınırı görünür |
| `multipurpose-floral-surface-100.jpg` | JPEG 896×1195 | 124380 | 1584×1250 / 604×473 / 326×252 | 320, 480, 768, 896 | 109% | contain · büyütme veya yumuşaklık riski |
| `permissive-lavender-lifestyle.jpg` | JPEG 896×1195 | 219487 | — / — / — | 320, 480, 768, 896 | 74% | Arşiv / türev / kapalı öğe · doğal kaynak sınırı görünür |
| `permissive-logo-catalog-CiuuMGKl.jpg` | JPEG 1135×375 | 143981 | — / — / — | Mevcut | — | Arşiv / türev / kapalı öğe · doğal kaynak sınırı görünür |
| `permissive-logo.png` | PNG 1135×352 | 324674 | 144×64 / 144×64 / 146×45 | Mevcut | — | contain · doğal kaynak sınırı görünür |
| `permissive-surface-collection.jpg` | JPEG 1408×768 | 482153 | — / — / — | 320, 480, 768, 1024, 1408 | 34% | Arşiv / türev / kapalı öğe · doğal kaynak sınırı görünür |
| `permissive-wet-wipes-collection.jpg` | JPEG 1376×768 | 286496 | 1625×270 / 645×270 / 356×170 | 320, 480, 768, 1024, 1376 | 67% | contain · büyütme veya yumuşaklık riski |
| `rose-120-open.jpg` | JPEG 896×1195 | 180959 | 384×512 / 384×512 / 147×196 | 320, 480, 768, 896 | 101% | contain · doğal kaynak sınırı görünür |
| `rose-120.jpg` | JPEG 896×1195 | 192273 | 1584×1250 / 604×473 / 326×252 | 320, 480, 768, 896 | 102% | contain · büyütme veya yumuşaklık riski |
| `rose-90-open-updated.jpg` | JPEG 896×1195 | 751090 | 384×512 / 384×512 / 147×196 | 320, 480, 768, 896 | 26% | contain · doğal kaynak sınırı görünür |
| `rose-90-print-open.jpg` | JPEG 896×1195 | 751090 | — / — / — | 320, 480, 768, 896 | 26% | Arşiv / türev / kapalı öğe · doğal kaynak sınırı görünür |
| `rose-90.jpg` | JPEG 896×1195 | 237826 | 1584×1250 / 604×473 / 326×252 | 320, 480, 768, 896 | 79% | contain · büyütme veya yumuşaklık riski |
| `tile-1-ZsX3mjEn.jpg` | JPEG 1100×880 | 63799 | — / — / — | Mevcut | — | Arşiv / türev / kapalı öğe · doğal kaynak sınırı görünür |
| `tiril-cherry-blossom-surface-cleaning-100-480w.webp` | WEBP 480×320 | 145194 | — / — / — | Mevcut | — | Arşiv / türev / kapalı öğe · doğal kaynak sınırı görünür |
| `tiril-cherry-blossom-surface-cleaning-100-960w.webp` | WEBP 960×640 | 535232 | — / — / — | Mevcut | — | Arşiv / türev / kapalı öğe · doğal kaynak sınırı görünür |
| `tiril-cherry-blossom-surface-cleaning-100.png` | PNG 1536×1024 | 1853436 | — / — / — | Mevcut | — | Arşiv / türev / kapalı öğe · doğal kaynak sınırı görünür |
| `tiril-cherry-blossom-surface-cleaning-100.webp` | WEBP 1536×1024 | 1236166 | 1584×1250 / 604×473 / 326×252 | Mevcut | — | contain · büyütme veya yumuşaklık riski |
| `tiril-fresh-surface-cleaning-100-480w.webp` | WEBP 480×270 | 135122 | — / — / — | Mevcut | — | Arşiv / türev / kapalı öğe · doğal kaynak sınırı görünür |
| `tiril-fresh-surface-cleaning-100-960w.webp` | WEBP 960×540 | 475236 | — / — / — | Mevcut | — | Arşiv / türev / kapalı öğe · doğal kaynak sınırı görünür |
| `tiril-fresh-surface-cleaning-100.png` | PNG 1672×941 | 1730454 | — / — / — | Mevcut | — | Arşiv / türev / kapalı öğe · doğal kaynak sınırı görünür |
| `tiril-fresh-surface-cleaning-100.webp` | WEBP 1672×941 | 1222976 | 1584×1250 / 604×473 / 326×252 | Mevcut | — | contain · doğal kaynak sınırı görünür |
| `tiril-logo-original.jpg` | JPEG 4984×1857 | 353589 | 125×47 / 125×47 / 125×47 | Mevcut | — | contain · doğal kaynak sınırı görünür |
| `tiril-logo.png` | PNG 1986×792 | 435969 | — / — / — | Mevcut | — | Arşiv / türev / kapalı öğe · doğal kaynak sınırı görünür |
| `tiril-remmy-120-hero-1440w.webp` | WEBP 1440×1040 | 58966 | 777×561 / 320×231 / 137×99 | Mevcut | — | contain · doğal kaynak sınırı görünür |
| `tiril-remmy-120-hero-480w.webp` | WEBP 480×347 | 14918 | — / — / — | Mevcut | — | Arşiv / türev / kapalı öğe · doğal kaynak sınırı görünür |
| `tiril-remmy-120-hero-960w.webp` | WEBP 960×693 | 34490 | — / — / — | Mevcut | — | Arşiv / türev / kapalı öğe · doğal kaynak sınırı görünür |
| `tiril-remmy-120.jpg` | JPEG 3840×2773 | 1873902 | 1584×1250 / 604×473 / 326×252 | 320, 480, 768, 1024, 1440, 1920, 2560, 3840 | 18% | contain · doğal kaynak sınırı görünür |
| `tiril-rose-120-hero-1440w.webp` | WEBP 1440×1040 | 68674 | 777×561 / 320×231 / 137×99 | Mevcut | — | contain · doğal kaynak sınırı görünür |
| `tiril-rose-120-hero-480w.webp` | WEBP 480×347 | 16718 | — / — / — | Mevcut | — | Arşiv / türev / kapalı öğe · doğal kaynak sınırı görünür |
| `tiril-rose-120-hero-960w.webp` | WEBP 960×693 | 39582 | — / — / — | Mevcut | — | Arşiv / türev / kapalı öğe · doğal kaynak sınırı görünür |
| `tiril-rose-120.jpg` | JPEG 3840×2773 | 1913665 | 1584×1250 / 604×473 / 326×252 | 320, 480, 768, 1024, 1440, 1920, 2560, 3840 | 21% | contain · doğal kaynak sınırı görünür |
| `tiril-white-flowers-120-hero-1440w.webp` | WEBP 1440×1040 | 55702 | 1017×734 / 389×281 / 175×127 | Mevcut | — | contain · doğal kaynak sınırı görünür |
| `tiril-white-flowers-120-hero-480w.webp` | WEBP 480×347 | 14496 | — / — / — | Mevcut | — | Arşiv / türev / kapalı öğe · doğal kaynak sınırı görünür |
| `tiril-white-flowers-120-hero-960w.webp` | WEBP 960×693 | 32872 | — / — / — | Mevcut | — | Arşiv / türev / kapalı öğe · doğal kaynak sınırı görünür |
| `tiril-white-flowers-120.jpg` | JPEG 3840×2773 | 1533981 | 1584×1250 / 604×473 / 326×252 | 320, 480, 768, 1024, 1440, 1920, 2560, 3840 | 20% | contain · doğal kaynak sınırı görünür |
| `v11-category-surface-reference.webp` | WEBP 281×111 | 36580 | 1107×350 / 442×331 / 243×178 | Mevcut | — | cover, cover · büyütme veya yumuşaklık riski |
| `v11-category-wipes-reference.webp` | WEBP 247×112 | 34782 | 1107×350 / 442×331 / 243×178 | Mevcut | — | cover, cover · büyütme veya yumuşaklık riski |
| `v11-hero-reference.webp` | WEBP 1006×281 | 251028 | 2056×1145 / 818×477 / 358×207 | Mevcut | — | cover · büyütme veya yumuşaklık riski |
| `wholesale-surface-cartons.jpg` | JPEG 1195×896 | 201547 | 452×339 / 452×339 / 125×94 | 320, 480, 768, 1024, 1195 | 68% | contain · doğal kaynak sınırı görünür |
| `wholesale-wet-wipes-cartons.jpg` | JPEG 1195×896 | 215175 | 452×339 / 452×339 / 125×94 | 320, 480, 768, 1024, 1195 | 67% | contain · doğal kaynak sınırı görünür |
