# KVKK ve Güvenlik Kontrol Listesi – DestekAI (Taslak)

- [x] **Yerel İşleme (Veri Dışarı Çıkmaz):** Tüm çıkarım işlemleri yerel Ollama konteyneri içinde çalışır; OpenAI, Gemini vb. bulut LLM API'lerine hiçbir istek gönderilmez.
- [x] **Sentetik Veri Kullanımı:** `degerlendirme/test_kumesi.jsonl` içindeki 30 örneğin tamamı sentetik olarak üretilmiştir (CC BY 4.0); gerçek kişi veya kurum verisi içermez.
- [x] **Kişisel Veri Saklamama:** Uygulama gelen müşteri taleplerini veritabanına veya kişi kimliğiyle ilişkilendirilmiş günlük dosyalarına kaydetmez.
- [x] **Ağ ve Port Güvenliği:** Ollama API'si (`11434`) yerel ağa açık değildir (`127.0.0.1:11434`). Dışarıya yalnızca `web` arayüz portu (`8080`) açılmıştır.
- [x] **Girdi Sınırı:** API (`POST /sor`) 5–1500 karakter arası girdi doğrulaması yapar.
- [x] **Gizli Bilgi Yönetimi:** Depoda `.env`, parola veya API anahtarı bulunmaz.
- [ ] **İstem Enjeksiyonu Testleri:** En az 5 güvenlik/konu dışı test vakası 2. hafta sonunda `degerlendirme/guvenlik_vakalari.jsonl` dosyasına eklenerek raporlanacaktır.
