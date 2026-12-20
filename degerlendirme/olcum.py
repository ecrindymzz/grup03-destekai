import json
import math
import statistics
import time
import urllib.request
from pathlib import Path

API_URL = "http://127.0.0.1:8000/sor"
TEST_DOSYASI = Path("degerlendirme/test_kumesi.jsonl")
CIKTI_DOSYASI = Path("/tmp/performans.md")
ISTEK_SAYISI = 20


def yuzdelik(degerler: list[float], p: float) -> float:
    sirali = sorted(degerler)
    n = len(sirali)
    if n == 0:
        return 0.0
    indeks = math.ceil((p / 100.0) * n) - 1
    indeks = max(0, min(indeks, n - 1))
    return sirali[indeks]


def istek_gonder(metin: str) -> tuple[float, float, int, bool]:
    govde = json.dumps({"metin": metin}).encode("utf-8")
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
    olcum = veri.get("olcum", {})
    sonuc = veri.get("sonuc", {})
    gecerli = all(k in sonuc for k in ("kategori", "aciliyet", "yanit_taslagi"))
    return sure, float(olcum.get("token_s", 0.0)), int(olcum.get("uretilen_token", 0)), gecerli


def main():
    ornekler = [
        json.loads(satir)
        for satir in TEST_DOSYASI.read_text(encoding="utf-8").splitlines()
        if satir.strip()
    ][:ISTEK_SAYISI]

    sureler, hizlar, tokenlar = [], [], []
    gecerli_sayisi = 0

    for i, o in enumerate(ornekler, start=1):
        try:
            sure, token_s, tok, gecerli = istek_gonder(o["metin"])
            sureler.append(sure)
            hizlar.append(token_s)
            tokenlar.append(tok)
            if gecerli:
                gecerli_sayisi += 1
            print(f"[{i}/{len(ornekler)}] ID {o['id']}: {sure:.2f} sn | {token_s:.2f} token/s | {tok} token", flush=True)
        except Exception as exc:
            print(f"[{i}/{len(ornekler)}] ID {o['id']}: HATA ({exc})", flush=True)

    p50 = yuzdelik(sureler, 50)
    p95 = yuzdelik(sureler, 95)
    ort_sure = statistics.mean(sureler) if sureler else 0.0
    ort_hiz = statistics.mean(hizlar) if hizlar else 0.0
    ort_tok = statistics.mean(tokenlar) if tokenlar else 0.0

    rapor = "\n".join([
        "# Performans ve Kaynak Ölçümü – DestekAI (G9)",
        "",
        f"- **Ölçülen İstek Sayısı:** {len(sureler)}/{len(ornekler)} (ilk {ISTEK_SAYISI} örnek, `temperature=0.1`, `seed=42`)",
        f"- **Model:** `qwen2.5:3b` (CPU, yerel Ollama)",
        f"- **Geçerli JSON Oranı:** %{(gecerli_sayisi / len(ornekler)) * 100:.1f} ({gecerli_sayisi}/{len(ornekler)})",
        "",
        "## Gecikme ve Üretim Hızı İstatistikleri",
        "",
        "| Metrik | Değer |",
        "| :--- | :---: |",
        f"| Minimum süre | {min(sureler):.2f} sn |",
        f"| Ortalama süre | {ort_sure:.2f} sn |",
        f"| **p50 (Medyan) süre** | **{p50:.2f} sn** |",
        f"| **p95 süre** | **{p95:.2f} sn** |",
        f"| Maksimum süre | {max(sureler):.2f} sn |",
        f"| Ortalama hız | {ort_hiz:.2f} token/s |",
        f"| Ortalama üretilen token | {ort_tok:.1f} token |",
        "",
        "*(Yüzdelik hesabı en yakın sıra / nearest-rank yöntemiyle yapılmıştır.)*",
        "",
    ])
    CIKTI_DOSYASI.write_text(rapor, encoding="utf-8")
    print("\n" + rapor)


if __name__ == "__main__":
    main()