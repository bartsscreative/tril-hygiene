# TİRİL Hygiene V1.2.1 — Canlı Demo QA

**PASS · GitHub Pages müşteri demosu doğrulandı · 28 Kasım 2026**

[Canlı demo](https://bartsscreative.github.io/tril-hygiene/) · [V1.2.1 etiketi](https://github.com/bartsscreative/tril-hygiene/tree/v1.2.1) · [Canlı QA’da doğrulanan Actions çalışması](https://github.com/bartsscreative/tril-hygiene/actions/runs/46143677430)

| Kontrol | Sonuç | Kanıt |
| --- | --- | --- |
| Bartss onayı ve tasarım kilidi | PASS | `site/` ağaç kimliği hem onaylı `v1.2` hem V1.2.1 için `8ab49b20c9da47d9ce2bf24a04eed17b0ce3e40f`. Ana sayfa, markalar, responsive düzen, renkler, başlıklar ve görseller birebir aynı. |
| Outfit, Figtree ve Arapça desteği | PASS | Canlı CSS’de Outfit/Figtree font zinciri, 600 hero başlık ağırlığı ve Noto Sans Arabic tanımı doğrulandı. 11 WOFF2, 1 TTF ve 4 OFL dosyası yerel baytlarla eşleşti. |
| Canlı rotalar ve dosyalar | PASS | 28 sayfa ve 65 varlık HTTP 200 döndü ve yerel çıktıyla bayt düzeyinde eşleşti. 864 belge bağlantısı/varlık referansı ve 45 kaynak varlığı hash kontrolünden geçti. |
| Ürün detayları ve galeriler | PASS | 12 ürün detayı açıldı. 12 galeride büyütme, Escape ile kapanma ve odak dönüşü doğrulandı. Dokuz çok görselli galeride küçük resim ve ok tuşu geçişi test edildi. |
| Masaüstü ve mobil menüler | PASS | TİRİL ve Permissive sırası, masaüstünde klavye/tıklama, mobilde iki seviyeli Escape ve marka rotalarına geçiş doğrulandı. |
| Marka ve kategori filtreleri | PASS | Permissive’de yüzey, 90’lı ve 120’li gruplar üçer sonuç verdi. Birleşik filtrelerde TİRİL + 90’lı boş sonuç ve Permissive + 90’lı/120’li üçer sonuç doğrulandı. |
| E-katalog | PASS | İki marka bağlantısı ve eski `#islak-mendil-90` adresinden Permissive kataloğuna geçiş doğrulandı. Yazdırma kontrolleri görünür. TİRİL ürün listesi mevcut. |
| Demo formu ve kişisel veri | PASS | Yedi alan devre dışı ve isimsiz. Formun gönderim hedefi yok. Düğme demo uyarısı gösterdi. Testte veri girilmedi. |
| CSP ve dizinleme | PASS | 28 sayfada `noindex, nofollow`, `form-action 'none'` ve `connect-src 'none'` doğrulandı. |
| Onaysız dil seçenekleri | PASS | EN, AR, DE, RU ve ES seçimleri Türkçe içeriği ve çeviri durumu uyarısını gösterdi. |
| Tarayıcı konsolu | PASS | 28 rota, galeri ve menü akışlarında hata veya uyarı görülmedi. |
| Yalnızca site yayını | PASS | `.github/workflows/pages.yml` aynı. Yayın girdisi `site/`. Belge, betik, QA çıktısı ve ZIP için canlı URL 404 döndü. |
| Alan adı kapsamı | PASS | HTTPS müşteri demosu `bartsscreative.github.io/tril-hygiene/` adresinde. Özel alan adı ve DNS üzerinde işlem yapılmadı. |
| Canlı ekran görüntüleri | PASS | Masaüstü 1440 × 900 ve mobil 390 × 844 görünüm alanlarında çekildi. Tarayıcı çerçevesi ve kaydırma payı JPEG ölçülerini etkileyebilir. |

Onaylı katalog PDF’leri teslim edilene kadar kataloglar web sayfası olarak sunulur. Yazdırma penceresinden dosya oluşturulması canlı QA kapsamına dahil edilmedi.

- [Canlı masaüstü ekran görüntüsü](qa/v1.2.1/desktop.jpg)
- [Canlı mobil ekran görüntüsü](qa/v1.2.1/mobile.jpg)
- [Canlı rota ve galeri ölçümleri](qa/v1.2.1/routes.json)
