# Yerelleştirme raporu

Türkçe metinler statik HTML'den alınır. `scripts/build_locales.py`, beş dilin JSON dosyalarını ve ortak terim sözlüğünü doğrular ve CSP ile uyumlu yerel `site/assets/locales.js` dosyasına derler. Normal derleme için çeviri modeli gerekmez.

Her yabancı dilde 458 kaynak dizesi kapsanır. İlk taslaklar yerel Argos modelleriyle hazırlandı. Ortak navigasyon, marka hero metinleri, yeni ürün adları ve temel arayüz terimleri sözlükte ayrıca düzenlendi. Ticari yayın öncesi beş dilin tamamında ana dil editörü ve müşteri onayı bekleniyor. Ürün adları ve teknik bilgiler de müşteri onayına tabi.

Dil seçimi `?lang=` bağlantıları, oturum depolaması ve tarayıcı geçmişiyle çalışır. Arapça için `lang=ar`, `dir=rtl` ve Noto Sans Arabic uygulanır. Marka adları, ürün kodları ve iletişim verileri kaynak biçimlerini korur.

## V1.4

Statik içerik anahtarı kapsamı beş yabancı dilin her birinde 475/475. Dört hero sahnesi, sahne okları ve göstergeleri, oynat/duraklat, yeni filtre etiketleri ve yukarı dönüş için yeni karşılıklar `locales/v14.json` içinde elle yazıldı. TİRİL ve Permissive adları değişmedi. Arapça slider okları ve swipe yönü RTL ile çalışır. V1.3’ten devreden yabancı dil metinleri için nihai ticari dil onayı bekleniyor.
