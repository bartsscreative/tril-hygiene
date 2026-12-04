# TİRİL Hygiene V1.4.2

Bartss müşteri demosu. V1.4.1 tabanı v1.4.1 etiketiyle  ffd151a commit numarasında saklandı.

- [Yerel önizleme](http://127.0.0.1:4183/tril-hygiene/)
- [GitHub Pages müşteri demosu](https://bartsscreative.github.io/tril-hygiene/)
- 30 rota, 14 ürün, altı dil.
- Mevcut GitHub Actions iş akışı yalnızca site klasörünü dağıtır.
- Gerçek domain, DNS, hosting ve kurumsal e-posta kapsam dışıdır.
- CSP, noindex/nofollow ve kapalı demo formu korunur.

Görseller için normal site derlemesinden sonra `python scripts/optimize_v142.py`, ardından `python scripts/build_locales.py` çalıştırılır.
