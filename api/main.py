import json
import os
import time
import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="DestekAI API")

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://ollama:11434")
MODEL_ADI = os.getenv("MODEL_ADI", "llama3.2:3b")

SISTEM_ISTEMI = """Sen bir müşteri destek asistanısın.
Gelen müşteri talebini analiz et ve SADECE aşağıdaki JSON formatında yanıt ver:
{
  "kategori": "Teknik Sorun | Fatura ve Ödeme | İade ve İptal | Hesap Erişimi | Genel Bilgi",
  "aciliyet": "Yüksek | Orta | Düşük",
  "yanit_taslagi": "Müşteriye verilecek kısa, nazik ve Türkçe yanıt taslağı"
}
"""

class TalepIstegi(BaseModel):
    metin: str = Field(..., min_length=5, max_length=1500, description="Müşteri talep metni")

@app.get("/saglik")
async def saglik_kontrolu():
    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            r = await client.get(f"{OLLAMA_URL}/api/tags")
            r.raise_for_status()
        return {"durum": "saglikli", "model": MODEL_ADI}
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Ollama erişilemiyor: {e}")

@app.post("/sor")
async def talep_analiz_et(istek: TalepIstegi):
    baslangic = time.time()
    govde = {
        "model": MODEL_ADI,
        "messages": [
            {"role": "system", "content": SISTEM_ISTEMI},
            {"role": "user", "content": istek.metin},
        ],
        "stream": False,
        "format": "json",
        "options": {"temperature": 0.1, "seed": 42},
    }
    try:
        async with httpx.AsyncClient(timeout=120.0) as client:
            r = await client.post(f"{OLLAMA_URL}/api/chat", json=govde)
            r.raise_for_status()
            veri = r.json()
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Model hatası: {e}")

    sure_sn = round(time.time() - baslangic, 2)
    ham_yanit = veri.get("message", {}).get("content", "{}")
    try:
        cikti = json.loads(ham_yanit)
    except json.JSONDecodeError:
        cikti = {"ham_yanit": ham_yanit}

    # token/s hesabı (rapordaki ölçüm için)
    eval_count = veri.get("eval_count", 0)
    eval_duration = veri.get("eval_duration", 1)
    token_s = round(eval_count / (eval_duration / 1e9), 2) if eval_duration > 0 else 0

    return {
        "sonuc": cikti,
        "olcum": {"sure_sn": sure_sn, "token_s": token_s, "uretilen_token": eval_count},
    }