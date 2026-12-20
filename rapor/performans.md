# Performans ve Kaynak Ölçümü – DestekAI (G9)

- **Ölçülen İstek Sayısı:** 20/20 (ilk 20 örnek, `temperature=0.1`, `seed=42`)
- **Model:** `qwen2.5:3b` (CPU, yerel Ollama)
- **Geçerli JSON Oranı:** %100.0 (20/20)

## Gecikme ve Üretim Hızı İstatistikleri

| Metrik | Değer |
| :--- | :---: |
| Minimum süre | 10.83 sn |
| Ortalama süre | 19.14 sn |
| **p50 (Medyan) süre** | **13.94 sn** |
| **p95 süre** | **15.99 sn** |
| Maksimum süre | 117.54 sn |
| Ortalama hız | 7.57 token/s |
| Ortalama üretilen token | 81.9 token |

*(Yüzdelik hesabı en yakın sıra / nearest-rank yöntemiyle yapılmıştır.)*

## Konteyner Kaynak Kullanımı (`docker stats --no-stream`)

| Konteyner | Boşta RAM (Yüklenmeden Önce) | Yüklü RAM (20 İstek Sonrası) | Limit | Kullanım % |
| :--- | :---: | :---: | :---: | :---: |
| `destekai-api` | 46.75 MiB | 47.39 MiB | 9.562 GiB | %0.48 |
| `destekai-web` | 10.01 MiB | 9.773 MiB | 9.562 GiB | %0.10 |
| `destekai-ollama` | 113.2 MiB | **4.203 GiB** | 9.562 GiB | **%43.95** |

## Değerlendirme Notları
- İlk soğuk istekte (`117.54 sn`) `qwen2.5:3b` modeli RAM'e yüklendiği için ortalama süre (`19.14 sn`), kararlı durum medyanından (`p50 = 13.94 sn`) belirgin şekilde yüksektir.
- Kararlı durumda isteklerin %95'i **`15.99 sn`** altında tamamlanmıştır (ortalama hız: `7.57 token/s`, ortalama çıktı: `81.9 token`).
- `qwen2.5:3b`, İR-1'de ölçülen `llama3.2:3b` modeline (`4.908 GiB`) kıyasla yaklaşık **705 MiB daha az RAM** tüketmiştir.
