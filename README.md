# Tril Hygiene V1.1

TİRİL ve Permissive için ayrı marka sayfaları bulunan statik katalog önizlemesi. V1.1 çalışması `develop/v1.1` dalındadır. [Proje bilgileri](PROJECT.md)

## Yerel önizleme

```sh
python scripts/preview.py
```

[V1.1 yerel demo](http://127.0.0.1:4174/tril-hygiene/) · [V1.0 canlı demo](https://bartsscreative.github.io/tril-hygiene/)

`site/` statik önizleme çıktısıdır. V1.0 kaynak rotalarından yeniden üretmek için Python 3 ve `lxml` ile `python scripts/build_v11.py` çalıştırılır. Git deposu dışında `--baseline /path/to/v1.0/site` kullanılır.

Yerel alt dizin ve dosya kontrolü `python scripts/verify.py http://127.0.0.1:4174/tril-hygiene/` ile çalıştırılır. Yayın için Bartss tasarım onayı gerekir.

V1.0 arşivleme betiği `scripts/capture.py` orijinal kaynak yakalama işlemini tanımlar. Yeniden arşivleme işlemi V1.0 için ayrı bir çalışma kopyasında yapılır.
