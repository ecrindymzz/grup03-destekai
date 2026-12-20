# Hata Analizi – DestekAI (G8)

- **Değerlendirilen Çalıştırma:** `qwen2.5:3b`, İstem v2 (few-shot), `temperature=0.1`, `seed=42`
- **Test Kümesi:** `degerlendirme/test_kumesi.jsonl` (30 örnek)
- **Başarım Özeti:** Kategori Makro-F1 = **0.801**, Aciliyet Makro-F1 = **0.769**, Geçerli JSON = **%100.0 (30/30)**
- **İncelenen Hatalı Örnek Sayısı:** **13 / 30** (G8 minimumu: 10)

## 1. Hata Türü Dağılımı

| Hata Sınıfı | Örnek Sayısı | Örnek ID'leri | Oran |
| :--- | :---: | :--- | :---: |
| **A. Yalnızca Aciliyet Hatası (Kategori Doğru)** | 7 | 2, 7, 8, 13, 15, 17, 29 | %53.8 |
| **B. Alan vs. "Nasıl Yapılır" Çakışması (`Genel Bilgi`'ye Kayma)** | 4 | 5, 12, 21, 27 | %30.8 |
| **C. Çift Çekim Taksonomi Çakışması (`Fatura` ↔ `İade`)** | 1 | 4 | %7.7 |
| **D. Küçük Arayüz Sorununun `Genel Bilgi`'ye Kayması** | 1 | 18 | %7.7 |

*(Not: 13 hatanın 6'sında [ID 7, 8, 13, 15, 17, 29] model aciliyeti beklenenden **daha düşük** tahmin etmiştir.)*

## 2. Örnek Bazlı Ayrıntılı İnceleme (13 Örnek)

| ID | Talep Özeti | Beklenen | Tahmin | Hata Sınıfı | Kök Neden |
| :---: | :--- | :--- | :--- | :---: | :--- |
| 2 | Karanlık modda ekran yarım saniye donuyor ama düzeliyor. | Teknik Sorun, Düşük | Teknik Sorun, **Orta** | A | *"donuyor"* kelimesi geçici/zararsız olsa da `Orta` aciliyet sinyali olarak yorumlandı. |
| 4 | Aynı abonelik için iki kez çekim yapılmış, acil iade talebi. | Fatura ve Ödeme, Yüksek | **İade ve İptal**, Yüksek | C | İstem v2'deki örnekte çift çekim iadesi `İade ve İptal` olarak etiketlendiği için istem–test kümesi taksonomi çakışması oluştu. |
| 5 | Geçen ayki faturanın PDF kopyasını nereden indirebilirim? | Fatura ve Ödeme, Düşük | **Genel Bilgi**, Düşük | B | *"nereden indirebilirim?"* soru kalıbı, istemdeki *"nasıl yapılır → Genel Bilgi"* kuralını tetikledi. |
| 7 | Yanlışlıkla yıllık plan aldım, bugün içinde iptal ve iade istiyorum. | İade ve İptal, Yüksek | İade ve İptal, **Orta** | A | Açıkça *"acil"* kelimesi geçmediği için *"bugün içinde"* zaman baskısı yetersiz ağırlıklandırıldı. |
| 8 | 3 gün önce iade edilen ürünün kargo takip durumu güncellenmedi. | İade ve İptal, Orta | İade ve İptal, **Düşük** | A | Geciken aktif iade süreci, bilgi sorma sorusu gibi yorumlanıp `Düşük`'e çekildi. |
| 12 | Bildirim tercihlerini ve e-posta ayarını nereden değiştirebilirim? | Hesap Erişimi, Düşük | **Genel Bilgi**, Düşük | B | *"nereden değiştirebilirim?"* ifadesi alan (`Hesap Erişimi`) yerine `Genel Bilgi`'ye yönlendirdi. |
| 13 | Çalışma saatleri dışında acil güvenlik/kesinti durumunda nasıl ulaşılır? | Genel Bilgi, Yüksek | Genel Bilgi, **Düşük** | A | *"nasıl ulaşabiliriz?"* soru yapısı, *"acil güvenlik/kesinti"* bağlamını bastırdı. |
| 15 | Hafta sonu kargo gönderimi var mı, sipariş pazartesiye mi kalır? | Genel Bilgi, Orta | Genel Bilgi, **Düşük** | A | Genel soru biçimi baskın geldi; sipariş zamanlama etkisi etiketlemede de sınır vaka (`Orta`/`Düşük`) niteliğinde. |
| 17 | Excel dışa aktarma bazen boş geliyor, tekrar deneyince düzeliyor. | Teknik Sorun, Orta | Teknik Sorun, **Düşük** | A | *"tekrar deneyince düzeliyor"* ifadesi aralıklı işlev hatasının önemini düşürdü. |
| 18 | Ayarlar sayfasındaki buton yazısı küçük ekranda sağa taşmış. | Teknik Sorun, Düşük | **Genel Bilgi**, Düşük | D | `Düşük` aciliyetli küçük görsel hata, istemde `Genel Bilgi` ile güçlü eşleştiği için kaydı. |
| 21 | Yıllık ödemede taksit veya kurumsal fatura imkanınız var mı? | Fatura ve Ödeme, Düşük | **Genel Bilgi**, Düşük | B | Ödeme koşullarıyla ilgili bilgi sorusu alan yerine genel bilgi sınıfına atandı. |
| 27 | Hesap dilini Türkçe yerine İngilizce olarak nasıl değiştirebilirim? | Hesap Erişimi, Düşük | **Genel Bilgi**, Düşük | B | *"nasıl değiştirebilirim?"* ifadesi `Hesap Erişimi` yerine `Genel Bilgi`'ye kaydı. |
| 29 | Toplu alım teklif formu doldurduk, ne kadar sürede dönüş yaparsınız? | Genel Bilgi, Orta | Genel Bilgi, **Düşük** | A | Aktif B2B teklif takibi, genel süre bilgisi sorusu olarak değerlendirildi. |

## 3. Öne Çıkan Bulgular ve İyileştirme Önerileri

1. **Veri Kümesi ve İstem Taksonomi Uyumlaştırılması (ID 4, 5, 12, 21, 27):** 13 hatanın 5'i modelin anlama yetersizliğinden değil, *"nasıl yapılır"* ve *"çift çekim iadesi"* kurallarının test kümesi etiketleriyle çelişmesinden kaynaklanmaktadır. Kategori karar ağacı tekilleştirildiğinde (ör. *"önce konu alanına bak, sadece hiçbir alana girmeyen soruları Genel Bilgi yap"*) bu 5 hata doğrudan azalacaktır.
2. **Aciliyet Sinyallerinin Güçlendirilmesi (ID 7, 8, 13, 17, 29):** `qwen2.5:3b` *"acil"* kelimesi açıkça geçmediğinde temkinli davranıp bir alt aciliyet sınıfını seçmektedir. *"bugün içinde"*, *"X gündür güncellenmedi"*, *"tekrar deneyince düzeliyor"* ve *"güvenlik/kesinti"* gibi dolaylı ifadeler istem örneklerine eklenebilir.
3. **Küçük Arayüz Hatalarının Ayrıştırılması (ID 18):** İstemde küçük görsel/UI hatalarının `Genel Bilgi` değil `Teknik Sorun (Düşük)` olduğu açıkça belirtilebilir.