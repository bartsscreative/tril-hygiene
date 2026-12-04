# TİRİL Hygiene V1.4.2

[Proje bilgileri](PROJECT.md) · [Test raporu](QA_REPORT.md)

```sh
python scripts/preview.py --port 4183
python scripts/verify.py http://127.0.0.1:4183/tril-hygiene/
```

Statik çıktı `site/` içindedir. Python ve lxml ile `python scripts/build_v14.py`, ardından `python scripts/optimize_v142.py` ve `python scripts/build_locales.py` çalıştırılarak yeniden üretilir. Git arşivi dışında başlangıç site kopyası `--baseline` ile belirtilebilir. Görsel türevler Pillow ile `python scripts/prepare_visuals.py` üzerinden üretilir.

Tarayıcı testi için Node ve Playwright ile `node scripts/qa_v14.cjs` çalıştırılır. `TIRIL_PREVIEW`, `TIRIL_PLAYWRIGHT` ve `TIRIL_CHROME` ortam değişkenleri sırasıyla başka bir önizleme adresi, Playwright modül yolu ve Chrome çalıştırılabilir dosyası seçer.
