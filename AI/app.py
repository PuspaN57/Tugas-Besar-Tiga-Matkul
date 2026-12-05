"""EcoCycle AI — FastAPI entry point (optional but professional)."""
from __future__ import annotations

import logging

from fastapi import FastAPI, File, HTTPException, UploadFile
from pydantic import BaseModel, Field

from services.cnn_service import CNNService
from services.random_forest_service import RandomForestService
from services.recommendation_service import RecommendationService

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)

app = FastAPI(title="EcoCycle AI API", version="1.0.0")


# ---------- Schemas ----------
class WasteFeatures(BaseModel):
    weight_kg: float = Field(..., ge=0)
    volume_liter: float = Field(..., ge=0)
    moisture_percent: float = Field(..., ge=0, le=100)
    calorific_value: float = Field(..., ge=0)
    recyclable_ratio: float = Field(..., ge=0, le=1)
    biodegradable_ratio: float = Field(..., ge=0, le=1)


# ---------- Endpoints ----------
@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/classify/image")
async def classify_image(file: UploadFile = File(...)) -> dict:
    """Classify a waste image with the CNN."""
    try:
        contents = await file.read()
        service = CNNService.get_instance()
        result = service.predict(contents)
        recs = RecommendationService.get_instance().recommend(result["label"])
        return {"classification": result, "recommendations": recs}
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@app.post("/classify/characteristics")
def classify_characteristics(payload: WasteFeatures) -> dict:
    """Classify waste by tabular characteristics with RF."""
    try:
        service = RandomForestService.get_instance()
        result = service.predict(payload.model_dump())
        recs = RecommendationService.get_instance().recommend(
            result["category"]
        )
        return {"classification": result, "recommendations": recs}
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc