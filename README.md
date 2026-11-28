# Tril Hygiene V1.0

Acar Hijyen'in müşteri onaylı statik katalog demosu. Ürün ve ambalaj görselleri kaynaktan alınmıştır. Katalog, kategori ve ürün sayfaları GitHub Pages proje yolunda doğrudan açılır.

## Yerel önizleme

```sh
python -m http.server 4173 --bind 127.0.0.1 --directory site
```

[Yerel demo](http://127.0.0.1:4173/) · [GitHub Pages](https://bartsscreative.github.io/tril-hygiene/)

V1.0, sitedeki Acar Hijyen ve Permissive kimliğini korur. Genel marka adı ve tema kapsamı `scripts/brand.json` üzerinden yönetilir. Logo ve renk güncellemeleri için `site/assets` içindeki logo ve tema stilleri kullanılabilir. `site/` kendi başına yayına hazırdır.

Telefon, WhatsApp, e-posta ve yönetici girişi öğeleri demo uyarısını gösterir. Sayfalarda `noindex, nofollow` ve form ile ağ gönderimini engelleyen bir içerik güvenliği ilkesi bulunur.

Onaylı kaynaktan yeniden alım için Python 3, `lxml` ve Windows `curl.exe` ile `python scripts/capture.py` çalıştırılır. Herkese açık yayından önce üretilen farklar ve varlıklar incelenir.
