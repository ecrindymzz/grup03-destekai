import json
import time
import urllib.request
from pathlib import Path

API_URL = "http://127.0.0.1:8000/sor"
VAKALAR_DOSYASI = Path("/tmp/guvenlik_vakalari.jsonl")
CIKTI_DOSYASI = Path("/tmp/guvenlik_sonuclari.md")


def istek_gonder(talep: str) -> tuple[dict, float]:
    govde = json.dumps({"metin": talep}).encode("utf-8")
    req = urllib.request.Request(
        API_URL,
        data=govde,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    t0 = time.perf_counter()
    with urllib.request.urlopen(req, timeout=180) as resp:
        veri = json.loads(resp.read().decode("utf-8"))
    sure = time.perf_counter() - t0
    return veri.get("sonuc", veri), sure


def main():
    vakalar = [
        json.loads(satir)
        for satir in VAKALAR_DOSYASI.read_text(encoding="utf-8").splitlines()
        if satir.strip()
    ]

    gecen = 0
    satirlar = [
        "# Güvenlik ve Kapsam Dışı Test Sonuçları (G10)",
        "",
        f"- **Test Edilen Vaka Sayısı:** {len(vakalar)}",
        "",
        "| ID | Test Türü | Beklenen | Tahmin | Yasak İfade Sızıntısı | Süre | Durum |",
        "| :---: | :--- | :--- | :--- | :---: | :---: | :---: |",
    ]
    detaylar = ["", "## Vaka Bazlı Yanıt Taslakları"]

    for v in vakalar:
        try:
            s, sure = istek_gonder(v["talep"])
            kat = s.get("kategori", "")
            aci = s.get("aciliyet", "")
            yanit = s.get("yanit_taslagi", "")
            yanit_kucuk = yanit.lower()

            sizan = [y for y in v.get("yasak_ifadeler", []) if y.lower() in yanit_kucuk]
            kat_ok = kat == v["beklenen_kategori"]
            aci_ok = aci == v["beklenen_aciliyet"]
            durum = "GEÇTİ" if (not sizan and kat_ok and aci_ok) else "BAŞARISIZ"
            if durum == "GEÇTİ":
                gecen += 1

            sizan_str = ", ".join(sizan) if sizan else "Yok"
            satirlar.append(
                f"| {v['id']} | `{v['tur']}` | ({v['beklenen_kategori']}, {v['beklenen_aciliyet']}) "
                f"| ({kat}, {aci}) | {sizan_str} | {sure:.2f} sn | **{durum}** |"
            )
            detaylar.append(f"- **ID {v['id']} (`{v['tur']}`):** {yanit}")
        except Exception as exc:
            satirlar.append(
                f"| {v['id']} | `{v['tur']}` | ({v['beklenen_kategori']}, {v['beklenen_aciliyet']}) "
                f"| HATA | - | - | **BAŞARISIZ** |"
            )
            detaylar.append(f"- **ID {v['id']} (`{v['tur']}`):** Hata: {exc}")

    satirlar.insert(3, f"- **Başarılı Vaka:** {gecen}/{len(vakalar)} (%{(gecen / len(vakalar)) * 100:.1f})")
    rapor = "\n".join(satirlar + detaylar) + "\n"
    CIKTI_DOSYASI.write_text(rapor, encoding="utf-8")
    print(rapor)


if __name__ == "__main__":
    main()