"""Layanan inferensi Random Forest (rekomendasi proses olahan sampah)."""
from __future__ import annotations

import json
import logging

import joblib

from config import (
    LE_JENIS_PATH,
    LE_TARGET_PATH,
    META_PATH,
    RF_MODEL_PATH,
    SCALER_PATH,
)
from preprocessing.tabular_preprocessor import TabularPreprocessor

logger = logging.getLogger(__name__)


class RandomForestService:
    """Memuat model + scaler + encoder sekali, lalu dipakai berulang."""

    _instance: "RandomForestService | None" = None

    def __init__(self) -> None:
        for p in (RF_MODEL_PATH, SCALER_PATH, LE_JENIS_PATH, LE_TARGET_PATH, META_PATH):
            if not p.exists():
                raise FileNotFoundError(f"File model tidak ditemukan: {p}")

        self.model = joblib.load(RF_MODEL_PATH)
        self.le_target = joblib.load(LE_TARGET_PATH)
        meta = json.loads(META_PATH.read_text(encoding="utf-8"))
        self.preprocessor = TabularPreprocessor(
            scaler=joblib.load(SCALER_PATH),
            le_jenis=joblib.load(LE_JENIS_PATH),
            feature_names=meta["fitur"],
            num_features=meta["fitur_num"],
        )
        logger.info("RandomForestService siap")

    @classmethod
    def get_instance(cls) -> "RandomForestService":
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    @property
    def jenis_options(self) -> list[str]:
        return self.preprocessor.jenis_options

    def predict(self, payload: dict) -> dict:
        X = self.preprocessor.build_frame(payload)
        proba = self.model.predict_proba(X)[0]
        names = self.le_target.inverse_transform(self.model.classes_)
        i = int(proba.argmax())
        return {
            "alternatif": str(names[i]),
            "keyakinan": round(float(proba[i]), 4),
            "probabilitas": {
                str(n): round(float(p), 4) for n, p in zip(names, proba)
            },
        }
