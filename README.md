# TİRİL Hygiene V1.2.1

TİRİL ve Permissive için ayrı marka sayfaları bulunan statik müşteri demosu. [Proje bilgileri](PROJECT.md)

## Yerel önizleme

```sh
python scripts/preview.py --port 4175
```

[V1.2.1 yerel demo](http://127.0.0.1:4175/tril-hygiene/) · [GitHub Pages müşteri demosu](https://bartsscreative.github.io/tril-hygiene/)

`site/` statik önizleme çıktısıdır. V1.0 kaynak rotalarından yeniden üretmek için Python 3 ve `lxml` ile `python scripts/build_v12.py` çalıştırılır. Git deposu dışında `--baseline /path/to/v1.0/site` kullanılır.

Yerel alt dizin ve dosya kontrolü `python scripts/verify.py http://127.0.0.1:4175/tril-hygiene/` ile çalıştırılır. Canlı yayın kontrolü aynı betikle GitHub Pages adresi verilerek yapılır.

V1.0 arşivleme betiği `scripts/capture.py` orijinal kaynak yakalama işlemini tanımlar. Yeniden arşivleme işlemi V1.0 için ayrı bir çalışma kopyasında yapılır.
