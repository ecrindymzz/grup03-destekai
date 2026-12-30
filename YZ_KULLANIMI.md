# Yapay Zekâ Araçlarının Kullanımı – Grup 03

Bu dosya, geliştirme ve belgeleme sürecinde kullanılan yapay zekâ araçlarını şeffaf biçimde listeler. **DestekAI uygulamasının kendisi hiçbir bulut LLM API'sine istek göndermez**; çalışma zamanında yalnızca yereldeki Ollama (`qwen2.5:3b`) servisini kullanır.

| Üye | Araç | Dosya / Bölüm | Amaç |
| :--- | :--- | :--- | :--- |
| Ecrin Duymaz | Gemini | `api/main.py`, `docker-compose.yml`, `Makefile`, `tests/test_api.py` | FastAPI şema doğrulama, Compose sağlık kontrolleri, CI ve guardrail kodu taslağı; ekip tarafından incelenip yerelde doğrulandı. |
| Ecrin Duymaz | Gemini | `web/index.html`, `web/stil.css`, `web/app.js`, `web/nginx.conf` | Mobil uyumlu çevrimdışı arayüz ve ters vekil (reverse proxy) yapılandırması taslağı. |
| Ecrin Duymaz | Gemini | `degerlendirme/olcum.py`, `degerlendirme/guvenlik_test.py`, `rapor/hata_analizi.md` | Değerlendirme, G9 performans ve G10 güvenlik test betikleri ile hata sınıflandırma tablosu taslağı. |
| Minel Nur Altun | Gemini | `degerlendirme/test_kumesi.jsonl`, `README.md` | Sentetik Türkçe destek talebi taslakları (her örnek ekip tarafından kontrol edilip düzenlendi) ve dokümantasyon düzenleme. |
| İlker Yasin Şimşek | Gemini | `ROLLER.md`, `veri/KAYNAK.md`, `rapor/model_karti.md`, `rapor/kvkk.md`, `YZ_KULLANIMI.md` | Şablon belgelerin proje yapısına uyarlanması ve yazım kontrolü. |

*Teslim edilen tüm kod ve rapor içerikleri ekip tarafından incelenmiş, yerelde çalıştırılarak doğrulanmıştır.*
