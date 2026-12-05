"""Random Forest inference service (waste characteristics classifier)."""
from __future__ import annotations

import logging
import pickle
from pathlib import Path
from typing import Union

import numpy as np

from config import RF_MODEL_PATH
from preprocessing.tabular_preprocessor import TabularPreprocessor

logger = logging.getLogger(__name__)


class RandomForestService:
    """Singleton-friendly wrapper around the trained RF model."""

    _instance: "RandomForestService | None" = None

    def __init__(self, model_path: Union[str, Path] = RF_MODEL_PATH) -> None:
        self.model_path = Path(model_path)
        if not self.model_path.exists():
            raise FileNotFoundError(f"RF model not found: {self.model_path}")

        with self.model_path.open("rb") as f:
            self.model = pickle.load(f)

        self.preprocessor = TabularPreprocessor()
        logger.info("RandomForestService loaded from %s", self.model_path)

    @classmethod
    def get_instance(cls) -> "RandomForestService":
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def predict(self, payload: dict) -> dict:
        """Predict category + probability distribution."""
        features = self.preprocessor.to_array(payload)
        prediction = self.model.predict(features)[0]

        result = {
            "category": str(prediction),
            "input_features": payload,
        }

        # Attach probabilities if supported
        if hasattr(self.model, "predict_proba"):
            proba = self.model.predict_proba(features)[0]
            classes = self.model.classes_
            result["probabilities"] = {
                str(c): round(float(p), 4)
                for c, p in zip(classes, proba)
            }
            result["confidence"] = round(float(np.max(proba)), 4)

        return result