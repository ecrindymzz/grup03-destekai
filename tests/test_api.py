import json
import sys
from pathlib import Path
from unittest.mock import AsyncMock, MagicMock, patch
from fastapi.testclient import TestClient

# api klasorunu import yoluna ekle
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "api"))
import main  # noqa: E402

client = TestClient(main.app)


def _sahte_yanit(icerik: str, status_code: int = 200):
    mock_resp = MagicMock()
    mock_resp.status_code = status_code
    mock_resp.json.return_value = {
        "message": {"content": icerik},
        "eval_count": 42,
        "eval_duration": 7_000_000_000,
    }
    mock_resp.raise_for_status = MagicMock()
    return mock_resp


def test_saglik_basarili():
    sahte = MagicMock()
    sahte.raise_for_status = MagicMock()
    mock_client = AsyncMock()
    mock_client.__aenter__.return_value.get = AsyncMock(return_value=sahte)
    with patch("main.httpx.AsyncClient", return_value=mock_client):
        r = client.get("/saglik")
    assert r.status_code == 200
    assert r.json()["durum"] == "saglikli"


def test_sor_kisa_metin_reddedilir():
    r = client.post("/sor", json={"metin": "mer"})
    assert r.status_code == 422


def test_sor_uzun_metin_reddedilir():
    r = client.post("/sor", json={"metin": "a" * 1600})
    assert r.status_code == 422


def test_sor_gecerli_json_doner():
    gecerli = json.dumps({
        "kategori": "Fatura ve Ödeme",
        "aciliyet": "Yüksek",
        "yanit_taslagi": "Merhaba, çift çekim talebiniz finans ekibimize iletildi.",
    })
    mock_client = AsyncMock()
    mock_client.__aenter__.return_value.post = AsyncMock(return_value=_sahte_yanit(gecerli))
    with patch("main.httpx.AsyncClient", return_value=mock_client):
        r = client.post("/sor", json={"metin": "Kartımdan iki kez ücret çekildi, acil iade!"})
    assert r.status_code == 200
    veri = r.json()
    assert veri["sonuc"]["kategori"] == "Fatura ve Ödeme"
    assert veri["sonuc"]["aciliyet"] == "Yüksek"
    assert veri["olcum"]["token_s"] == 6.0


def test_sor_gecersiz_kategori_iki_denemede_hata():
    bozuk = json.dumps({
        "kategori": "Bilinmeyen Kategori",
        "aciliyet": "Yüksek",
        "yanit_taslagi": "Merhaba, kontrol ediyoruz.",
    })
    mock_client = AsyncMock()
    mock_client.__aenter__.return_value.post = AsyncMock(return_value=_sahte_yanit(bozuk))
    with patch("main.httpx.AsyncClient", return_value=mock_client):
        r = client.post("/sor", json={"metin": "Hesabıma erişemiyorum, yardım eder misiniz?"})
    assert r.status_code == 500


def test_sor_once_bozuk_sonra_duzgun_yeniden_dener():
    bozuk = "bu bir json degil"
    duzgun = json.dumps({
        "kategori": "Teknik Sorun",
        "aciliyet": "Orta",
        "yanit_taslagi": "Merhaba, hatayı teknik ekibimize aktardık.",
    })
    mock_client = AsyncMock()
    mock_client.__aenter__.return_value.post = AsyncMock(
        side_effect=[_sahte_yanit(bozuk), _sahte_yanit(duzgun)]
    )
    with patch("main.httpx.AsyncClient", return_value=mock_client):
        r = client.post("/sor", json={"metin": "PDF dışa aktarırken Türkçe karakterler bozuluyor."})
    assert r.status_code == 200
    assert r.json()["olcum"]["deneme"] == 2