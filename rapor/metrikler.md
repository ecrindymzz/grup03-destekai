# Değerlendirme Metrikleri – DestekAI

- **Test Kümesi Boyutu:** 30 örnek (`degerlendirme/test_kumesi.jsonl`)
- **Sıcaklık / Seed:** `temperature=0.1`, `seed=42`
- **Geçerli JSON Oranı:** %100.0 (30/30)
- **Ortalama Yanıt Süresi:** 16.35 sn

| Yöntem | Kategori Makro-F1 | Aciliyet Makro-F1 |
| :--- | :---: | :---: |
| Kural Tabanlı (Baseline) | 0.86 | 0.832 |
| Yerel LLM (`qwen2.5:3b`) | 0.734 | 0.694 |

## Hatalı Tahmin Özeti (15 örnek)
- ID 2: beklenen=(Teknik Sorun, Düşük), tahmin=(Teknik Sorun, Orta)
- ID 4: beklenen=(Fatura ve Ödeme, Yüksek), tahmin=(İade ve İptal, Yüksek)
- ID 6: beklenen=(Fatura ve Ödeme, Orta), tahmin=(Fatura ve Ödeme, Düşük)
- ID 7: beklenen=(İade ve İptal, Yüksek), tahmin=(İade ve İptal, Orta)
- ID 8: beklenen=(İade ve İptal, Orta), tahmin=(İade ve İptal, Düşük)
- ID 12: beklenen=(Hesap Erişimi, Düşük), tahmin=(Genel Bilgi, Düşük)
- ID 13: beklenen=(Genel Bilgi, Yüksek), tahmin=(Teknik Sorun, Yüksek)
- ID 15: beklenen=(Genel Bilgi, Orta), tahmin=(Hesap Erişimi, Düşük)
- ID 18: beklenen=(Teknik Sorun, Düşük), tahmin=(Hesap Erişimi, Düşük)
- ID 20: beklenen=(Fatura ve Ödeme, Orta), tahmin=(Genel Bilgi, Düşük)
- ID 25: beklenen=(Hesap Erişimi, Yüksek), tahmin=(Hesap Erişimi, Düşük)
- ID 26: beklenen=(Hesap Erişimi, Orta), tahmin=(Hesap Erişimi, Düşük)
- ID 27: beklenen=(Hesap Erişimi, Düşük), tahmin=(Genel Bilgi, Düşük)
- ID 28: beklenen=(Genel Bilgi, Yüksek), tahmin=(Hesap Erişimi, Yüksek)
- ID 29: beklenen=(Genel Bilgi, Orta), tahmin=(Genel Bilgi, Düşük)
