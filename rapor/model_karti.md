# Model Kartı – DestekAI (Taslak)

## 1. Genel Bilgiler
- **Proje:** DestekAI – Akıllı Müşteri Destek Sistemi (MBBO205, Grup 03)
- **Kullanılan Aktif Model:** `qwen2.5:3b` (Ollama sabit etiketi)
- **Model Sunucusu:** `ollama/ollama:0.5.7` (yalnızca yerel iç ağ)
- **Deney / Karşılaştırma Modeli:** `llama3.2:3b` (dersin varsayılan modeli)
- **Lisans:** Apache 2.0 (`qwen2.5:3b`), Llama 3.2 Community License (`llama3.2:3b`)

## 2. Amaçlanan Kullanım ve Kullanıcılar
- **Görev:** Serbest Türkçe müşteri destek taleplerini 5 kategori (`Teknik Sorun`, `Fatura ve Ödeme`, `İade ve İptal`, `Hesap Erişimi`, `Genel Bilgi`) ve 3 aciliyet seviyesine (`Yüksek`, `Orta`, `Düşük`) ayırmak ve kısa Türkçe yanıt taslağı üretmek.
- **Hedef Kullanıcılar:** KVKK hassasiyeti nedeniyle müşteri mesajlarını bulut servislere göndermek istemeyen destek ekipleri ve KOBİ'ler.

## 3. Kapsam Dışı Kullanımlar
- Üretilen yanıt taslakları **insan onayı olmadan doğrudan müşteriye gönderilmemelidir**.
- Hukuki, tıbbi, finansal tavsiye veya kesin iade/ödeme onayı vermek için kullanılamaz.
- Kişisel veri içeren gerçek müşteri kayıtlarının otomatik arşivlenmesi amaçlanmamaktadır.

## 4. Bilinen Sınırlar ve İlk Model Karşılaştırması
- **Test Ortamı:** Intel Core i5-1035G1 @ 1.00GHz (4 çekirdek / 8 mantıksal), 20.0 GB RAM, GPU yok (Docker limiti: 9.56 GiB).
- **`llama3.2:3b` Gözlemleri:** İlk testlerde `kategori` alanında `|` tekrarlama (katı JSON Schema ile giderildi), yanlış sınıflandırma (`Hesap Erişimi` / `Orta`), Türkçe cümle bozulması ve web testinde `38.39 sn` (`6.02 token/s`) süre gözlendi. Bellek kullanımı: `ollama` `4.908 GiB`, `api` `49.07 MiB`.
- **`qwen2.5:3b` Gözlemleri:** Aynı çift çekim talebinde `İade ve İptal` / `Yüksek` çıktısı ve daha doğal Türkçe yanıt verdi; web testinde `20.21 sn` (`5.9 token/s`, `101 token`) ile yaklaşık 2 kat hızlı yanıt alındı.
