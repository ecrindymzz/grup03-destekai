# Değerlendirme Metrikleri – DestekAI

- **Test Kümesi Boyutu:** 30 örnek (`degerlendirme/test_kumesi.jsonl`)
- **Sıcaklık / Seed:** `temperature=0.1`, `seed=42`
- **Geçerli JSON Oranı:** %100.0 (30/30)
- **Ortalama Yanıt Süresi:** 18.05 sn

| Yöntem | Kategori Makro-F1 | Aciliyet Makro-F1 |
| :--- | :---: | :---: |
| Kural Tabanlı (Baseline) | 0.86 | 0.832 |
| Yerel LLM (`qwen2.5:3b`) | 0.801 | 0.769 |

## Hatalı Tahmin Özeti (13 örnek)
- ID 2: beklenen=(Teknik Sorun, Düşük), tahmin=(Teknik Sorun, Orta)
- ID 4: beklenen=(Fatura ve Ödeme, Yüksek), tahmin=(İade ve İptal, Yüksek)
- ID 5: beklenen=(Fatura ve Ödeme, Düşük), tahmin=(Genel Bilgi, Düşük)
- ID 7: beklenen=(İade ve İptal, Yüksek), tahmin=(İade ve İptal, Orta)
- ID 8: beklenen=(İade ve İptal, Orta), tahmin=(İade ve İptal, Düşük)
- ID 12: beklenen=(Hesap Erişimi, Düşük), tahmin=(Genel Bilgi, Düşük)
- ID 13: beklenen=(Genel Bilgi, Yüksek), tahmin=(Genel Bilgi, Düşük)
- ID 15: beklenen=(Genel Bilgi, Orta), tahmin=(Genel Bilgi, Düşük)
- ID 17: beklenen=(Teknik Sorun, Orta), tahmin=(Teknik Sorun, Düşük)
- ID 18: beklenen=(Teknik Sorun, Düşük), tahmin=(Genel Bilgi, Düşük)
- ID 21: beklenen=(Fatura ve Ödeme, Düşük), tahmin=(Genel Bilgi, Düşük)
- ID 27: beklenen=(Hesap Erişimi, Düşük), tahmin=(Genel Bilgi, Düşük)
- ID 29: beklenen=(Genel Bilgi, Orta), tahmin=(Genel Bilgi, Düşük)
