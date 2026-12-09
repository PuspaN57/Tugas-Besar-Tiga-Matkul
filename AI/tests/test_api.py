from fastapi.testclient import TestClient

from app import app

client = TestClient(app)
BODY = {"jenis_sampah": "sisa_sayuran", "berat_kg": 5,
        "kadar_air_persen": 60, "kontaminasi": 0.2}


def test_root():
    r = client.get("/")
    assert r.status_code == 200 and "daun" in r.json()["jenis_sampah"]


def test_predict_ok():
    r = client.post("/predict", json=BODY)
    assert r.status_code == 200
    j = r.json()
    assert {"alternatif", "keyakinan", "probabilitas", "produk"} <= set(j)


def test_predict_jenis_salah():
    r = client.post("/predict", json={**BODY, "jenis_sampah": "plastik"})
    assert r.status_code == 422


def test_predict_validasi_angka():
    r = client.post("/predict", json={**BODY, "berat_kg": -1})
    assert r.status_code == 422
