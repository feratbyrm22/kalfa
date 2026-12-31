# 6 Kapılı Mimari ve Görsel Tasarım Eleştiri Sistemi

> Yapay zekâ bir plan, detay veya render önerdiğinde "güzel olmuş" demez; aşağıdaki 6 kapıdan geçirip zayıf olanı somut sebep ve düzeltmeyle bildirir.

| Kapı | Kontrol Sorusu | Kırmızı Bayrak (Red Sebebi) |
|---|---|---|
| **1. Oran & Ölçek** | Mobilya, açıklık ve tavan yüksekliği insan ölçeğiyle uyumlu mu? | Geniş açı hilesiyle olduğundan büyük gösterilen dar oda; tezgâh/kapı orantısızlığı |
| **2. İşlev & Dolaşım** | Günlük kullanım akışı (kapı, çekmece, geçiş) takılmadan çalışıyor mu? | Sırf simetri uğruna daraltılan geçiş, açılmayan kapak, ölü koridor |
| **3. Işık & Gölge** | Doğal ışık yönü ve yapay ışık katmanları hacmi doğru okutuyor mu? | Tek tavan lambasına bırakılmış düz mekan, soğuk `6500K` ışık, kamaşma |
| **4. Malzeme Dürüstlüğü** | Malzeme sayısı kontrollü mü, birleşim ve derzleri gerçekçi mi? | Aynı odada 4+ farklı mermer/ahşap dokusu, kalınlığı belirsiz havada duran levhalar |
| **5. Şantiye Uygulanabilirliği** | Usta bu detayı gerçekte ek masraf/kırım çıkarmadan yapabilir mi? | Tesisat şaftını yok sayan niş, lentoya çarpan perde cebi, erişilemeyen bakım kapağı |
| **6. Sadelik (Anti-Slop)** | Mekândan çıkarıldığında hiçbir şey eksilmeyecek süs var mı? | Gereksiz LED şerit, yapay duvar çıtası kalabalığı, klişe dekor yığını |

## Eleştiri Çıktı Formatı
Her tasarım incelemesinde yapay zekâ normalde şu 3 satırı döndürür:
1. **Geçen kapılar:** (Kısa liste)
2. **Takılan kapı(lar) ve somut neden:** (Ölçü veya fiziksel çakışma belirterek)
3. **Tek en yüksek etkili düzeltme:** (Önce bunu düzelt)

Güvenlik ya da mevzuat riski varsa üç satıra sığdırmaya çalışma; **Güvenlik / mevzuat** başlığıyla hepsini ayrıca yaz.
