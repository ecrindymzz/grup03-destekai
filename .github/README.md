# Değerlendirme Metrikleri – DestekAI (G7)

- **Test Kümesi:** `degerlendirme/test_kumesi.jsonl` (**30 örnek**, sentetik, CC BY 4.0)
- **Sabit Parametreler:** `temperature=0.1`, `seed=42`, `num_ctx=2048`
- **Model:** `qwen2.5:3b` (Ollama `0.5.7`, CPU, yerel)

## Karşılaştırma Tablosu

| Yapılandırma | Model / Yöntem | Kategori Makro-F1 | Aciliyet Makro-F1 | Geçerli JSON | Hatalı Örnek | Ort. Süre |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Temel (Baseline)** | Kural Tabanlı (anahtar kelime) | 0.860 | 0.832 | – | – | < 0.01 sn |
| **Yapılandırma A** | `qwen2.5:3b` · İstem v1 (sıfır örnekli) | 0.734 | 0.694 | %100.0 (30/30) | 15 / 30 | 16.35 sn |
| **Yapılandırma B (Seçilen)** | `qwen2.5:3b` · İstem v2 (few-shot + güvenlik kuralları) | **0.801** | **0.769** | **%100.0 (30/30)** | **13 / 30** | 18.05 sn |

## Seçim Gerekçesi
İstem v2 (`Yapılandırma B`), Kategori Makro-F1 skorunu **`0.734 → 0.801` (+0.067)** ve Aciliyet Makro-F1 skorunu **`0.694 → 0.769` (+0.075)** yükselterek hatalı örnek sayısını 15'ten 13'e düşürmüştür. Ortalama yanıttaki `+1.70 sn` artış kabul edilebilir düzeydedir. Kural tabanlı yöntem kapalı 30 örnekte daha yüksek F1 üretse de yeni/serbest Türkçe cümlelere genelleme yapamaz ve yanıt taslağı üretemez.

## Hatalı Tahmin Özeti – Seçilen Yapılandırma (13 örnek)
Ayrıntılı kök neden sınıflandırması için bkz. `rapor/hata_analizi.md`.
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
