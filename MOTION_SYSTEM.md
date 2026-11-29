# V1.4 hareket sistemi

| Bileşen | Uygulama |
| --- | --- |
| Hero | 6 sn sahne süresi, 920 ms crossfade, 600 ms fade-up ve hafif yakınlaşma. Sabit sahne alanı, geçiş boyunca içerik kaymasını önler. |
| Kontroller | Önceki, sonraki, dört sahne düğmesi, oynat/duraklat, ilerleme çizgisi ve manuel geçişlerde canlı bildirim. Oklar, Home/End ve yatay dokunma hareketi desteklenir. |
| Duraklatma | Klavye odağı, görünmeyen sekme ve manuel duraklatma sayacı durdurur. Reduced motion otomatik oynatmayı ve gereksiz animasyonları kapatır. |
| Görsel yükleme | İlk sahne yüksek öncelikli. Diğer sahneler seçimde veya otomatik geçiş öncesi yüklenir. Ambalajlarda `object-fit: contain`. |
| Scroll reveal | IntersectionObserver ve tek seferlik 16 px hareket. 480 ms geçiş ve en çok 90 ms stagger. İlk görünümdeki içerik hazır kalır. |
| Butonlar | 180–200 ms geçişler, görünür klavye odağı, hover yükselmesi ve tıklama ölçeği. |
| Yukarı dönüş | 400 px kaydırma eşiği, güvenli kenar boşluğu, klavye odağı ve reduced motion ile anında kaydırma. |
| Sayfa geçişi | Aynı kaynakta 180 ms native View Transition. Normal HTML bağlantıları, dil parametresi, tarayıcı geçmişi ve harici bağlantılar korunur. |

Animasyonlar `site/assets/v14.css` ve `site/assets/v14.js` içinde. Hareket sistemi yerel tarayıcı API’leriyle çalışır. JavaScript kapalıyken ilk hero sahnesi ve sayfa içeriği görünür kalır.
