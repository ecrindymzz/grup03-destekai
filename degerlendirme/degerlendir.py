import json
import urllib.request
from pathlib import Path
from collections import Counter

KATEGORILER = [
    "Teknik Sorun",
    "Fatura ve Ödeme",
    "İade ve İptal",
    "Hesap Erişimi",
    "Genel Bilgi",
]

TEST_DOSYASI = Path("degerlendirme/test_kumesi.jsonl")
RAPOR_DOSYASI = Path("rapor/metrikler.md")
API_URL = "http://localhost:8080/api/sor"


def kural_tabanli_tahmin(metin: str) -> tuple[str, str]:
    m = metin.lower()
    if any(k in m for k in ["fatura", "ödeme", "kart", "ücret", "çekim", "provizyon", "vergi", "taksit"]):
        kat = "Fatura ve Ödeme"
    elif any(k in m for k in ["iade", "iptal", "cayma", "abonelik iptal", "kusurlu"]):
        kat = "İade ve İptal"
    elif any(k in m for k in ["şifre", "giriş", "hesab", "sms", "doğrulama", "askıya", "bildirim", "dil"]):
        kat = "Hesap Erişimi"
    elif any(k in m for k in ["hata", "500", "donuyor", "çök", "kapanıyor", "pdf", "excel", "bozuk", "arayüz"]):
        kat = "Teknik Sorun"
    else:
        kat = "Genel Bilgi"

    if any(k in m for k in ["acil", "hemen", "çalışamıyor", "iki kez", "kilitle", "kriz"]):
        aci = "Yüksek"
    elif any(k in m for k in ["nasıl", "nereden", "var mı", "indirim", "cayma bedeli"]):
        aci = "Düşük"
    else:
        aci = "Orta"
    return kat, aci


def makro_f1(gercekler: list[str], tahminler: list[str], etiketler: list[str]) -> float:
    f1_list = []
    for e in etiketler:
        tp = sum(1 for g, t in zip(gercekler, tahminler) if g == e and t == e)
        fp = sum(1 for g, t in zip(gercekler, tahminler) if g != e and t == e)
        fn = sum(1 for g, t in zip(gercekler, tahminler) if g == e and t != e)
        if tp == 0 and (fp == 0 or fn == 0):
            f1_list.append(0.0)
        else:
            p = tp / (tp + fp) if (tp + fp) > 0 else 0.0
            r = tp / (tp + fn) if (tp + fn) > 0 else 0.0
            f1_list.append(2 * p * r / (p + r) if (p + r) > 0 else 0.0)
    return round(sum(f1_list) / len(etiketler), 3)


def llm_sor(metin: str) -> dict:
    req = urllib.request.Request(
        API_URL,
        data=json.dumps({"metin": metin}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main():
    ornekler = [
        json.loads(satir)
        for satir in TEST_DOSYASI.read_text(encoding="utf-8").splitlines()
        if satir.strip()
    ]
    g_kat = [o["beklenen_kategori"] for o in ornekler]
    g_aci = [o["beklenen_aciliyet"] for o in ornekler]

    # 1. Kural tabanli baseline
    kural_kat, kural_aci = zip(*(kural_tabanli_tahmin(o["metin"]) for o in ornekler))
    k_kat_f1 = makro_f1(g_kat, list(kural_kat), KATEGORILER)
    k_aci_f1 = makro_f1(g_aci, list(kural_aci), ["Yüksek", "Orta", "Düşük"])

    # 2. Yerel LLM sistemi
    llm_kat, llm_aci, sureler = [], [], []
    gecerli_json = 0
    hatalar = []
    for o in ornekler:
        try:
            veri = llm_sor(o["metin"])
            s = veri["sonuc"]
            llm_kat.append(s["kategori"])
            llm_aci.append(s["aciliyet"])
            sureler.append(veri["olcum"]["sure_sn"])
            gecerli_json += 1
            if s["kategori"] != o["beklenen_kategori"] or s["aciliyet"] != o["beklenen_aciliyet"]:
                hatalar.append(
                    f"- ID {o['id']}: beklenen=({o['beklenen_kategori']}, {o['beklenen_aciliyet']}), "
                    f"tahmin=({s['kategori']}, {s['aciliyet']})"
                )
        except Exception as e:
            llm_kat.append("HATA")
            llm_aci.append("HATA")
            hatalar.append(f"- ID {o['id']}: API/JSON hatası ({e})")

    l_kat_f1 = makro_f1(g_kat, llm_kat, KATEGORILER)
    l_aci_f1 = makro_f1(g_aci, llm_aci, ["Yüksek", "Orta", "Düşük"])
    ort_sure = round(sum(sureler) / len(sureler), 2) if sureler else 0
    json_oran = round(100 * gecerli_json / len(ornekler), 1)

    RAPOR_DOSYASI.parent.mkdir(parents=True, exist_ok=True)
    rapor = f"""# Değerlendirme Metrikleri – DestekAI

- **Test Kümesi Boyutu:** {len(ornekler)} örnek (`{TEST_DOSYASI}`)
- **Sıcaklık / Seed:** `temperature=0.1`, `seed=42`
- **Geçerli JSON Oranı:** %{json_oran} ({gecerli_json}/{len(ornekler)})
- **Ortalama Yanıt Süresi:** {ort_sure} sn

| Yöntem | Kategori Makro-F1 | Aciliyet Makro-F1 |
| :--- | :---: | :---: |
| Kural Tabanlı (Baseline) | {k_kat_f1} | {k_aci_f1} |
| Yerel LLM (`qwen2.5:3b`) | {l_kat_f1} | {l_aci_f1} |

## Hatalı Tahmin Özeti ({len(hatalar)} örnek)
""" + ("\n".join(hatalar) if hatalar else "- Hatalı tahmin yok.") + "\n"

    RAPOR_DOSYASI.write_text(rapor, encoding="utf-8")
    print(rapor)


if __name__ == "__main__":
    main()