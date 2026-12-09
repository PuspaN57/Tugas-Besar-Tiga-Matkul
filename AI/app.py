"""API EcoCycle (FastAPI). Jalankan dari folder AI/:  uvicorn app:app --reload"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from services.random_forest_service import RandomForestService
from services.recommendation_service import RecommendationService

app = FastAPI(title="EcoCycle API")

# Izinkan akses dari Flutter web / emulator saat development.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

rf = RandomForestService.get_instance()
rekomendasi = RecommendationService.get_instance()


class SampahIn(BaseModel):
    jenis_sampah: str
    berat_kg: float = Field(gt=0)
    kadar_air_persen: float = Field(ge=0, le=100)
    kontaminasi: float = Field(ge=0, le=1)


@app.get("/")
def cek():
    return {"status": "ok", "jenis_sampah": rf.jenis_options}


@app.post("/predict")
def predict(d: SampahIn):
    try:
        hasil = rf.predict(d.model_dump())
    except ValueError as exc:
        raise HTTPException(422, str(exc)) from exc

    hasil["produk"] = (
        []
        if hasil["alternatif"] == "tidak_layak"
        else rekomendasi.recommend(
            hasil["alternatif"],
            jenis_sampah=d.jenis_sampah,
            kadar_air_persen=d.kadar_air_persen,
            kontaminasi=d.kontaminasi,
        )
    )
    return hasil
