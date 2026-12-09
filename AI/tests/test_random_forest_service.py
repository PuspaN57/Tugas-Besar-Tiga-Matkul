"""Tes RandomForestService memakai model asli di AI/model/."""
import pytest

from services.random_forest_service import RandomForestService

KELAS = {"biogas", "bokashi", "eco_enzyme", "kompos", "pakan_ternak", "tidak_layak"}
PAYLOAD = {
    "jenis_sampah": "sisa_sayuran",
    "berat_kg": 5,
    "kadar_air_persen": 60,
    "kontaminasi": 0.2,
}


@pytest.fixture(scope="module")
def svc():
    return RandomForestService()


def test_predict_schema(svc):
    r = svc.predict(PAYLOAD)
    assert r["alternatif"] in KELAS
    assert set(r["probabilitas"]) == KELAS
    assert abs(sum(r["probabilitas"].values()) - 1) < 0.01
    assert 0 <= r["keyakinan"] <= 1


def test_jenis_tidak_dikenal(svc):
    with pytest.raises(ValueError, match="tidak dikenal"):
        svc.predict({**PAYLOAD, "jenis_sampah": "plastik"})


def test_fitur_kurang(svc):
    with pytest.raises(ValueError, match="Missing required features"):
        svc.predict({"jenis_sampah": "daun"})
