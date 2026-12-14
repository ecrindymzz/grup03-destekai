# Takım ve Rol Dağılımı – Grup 03 (DestekAI)

**Grup Temsilcisi:** Ecrin Duymaz  
**Üyeler:** Ecrin Duymaz, Minel Nur Altun, İlker Yasin Şimşek

Grubumuz 3 kişiden oluştuğu için yönerge gereği **R4 (Arayüz, MLOps ve Etik)** rolünün sorumlulukları kapsam azaltılmadan diğer üç üye arasında paylaştırılmıştır.

| Üye | Birincil Rol | Sorumluluk Alanı | Paylaşılan R4 Görevleri |
| :--- | :--- | :--- | :--- |
| **Ecrin Duymaz** | **R1 – Veri ve Değerlendirme** | Sentetik veri kümesi (`test_kumesi.jsonl`), değerlendirme betiği, Macro-F1 ve karışıklık matrisi, hata analizi | `rapor/model_karti.md`, `rapor/kvkk.md`, ilerleme ve final raporları |
| **Minel Nur Altun** | **R2 – LLM ve İstem** | Model seçimi, sistem istemi, JSON çıktı şeması, kural tabanlı temel karşılaştırma, ret/hata davranışı | Güvenlik ve istem enjeksiyonu test vakaları (`guvenlik_vakalari.jsonl`), `YZ_KULLANIMI.md` |
| **İlker Yasin Şimşek** | **R3 – Dağıtım (Docker)** | `Dockerfile`, `docker-compose.yml`, sağlık kontrolleri, kalıcı hacimler, ağ/port güvenliği, kaynak ölçümü (`token/s`, RAM) | Duyarlı web arayüzü (`web/`), `pytest` testleri ve GitHub Actions CI |

## Git Çalışma Düzeni
- `main` dalına doğrudan commit atılmaz; her görev ayrı bir dalda geliştirilir.
- Her PR en az bir başka grup üyesinin onayı (`Approve`) sonrasında `main` dalına birleştirilir.
- Proje boyunca her üye en az 3 anlamlı PR ve başkalarının PR'larında en az 2 inceleme tamamlar.
