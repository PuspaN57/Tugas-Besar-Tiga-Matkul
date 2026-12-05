"""CNN inference service (MobileNetV2 waste image classifier)."""
from __future__ import annotations

import logging
from pathlib import Path
from typing import Union

import numpy as np
from tensorflow.keras.models import load_model

from config import CNN_CLASSES, CNN_CONFIDENCE_THRESHOLD, CNN_MODEL_PATH
from preprocessing.image_preprocessor import ImagePreprocessor

logger = logging.getLogger(__name__)


class CNNService:
    """Singleton-friendly wrapper around the trained CNN model."""

    _instance: "CNNService | None" = None

    def __init__(
        self,
        model_path: Union[str, Path] = CNN_MODEL_PATH,
        class_names: list[str] | None = None,
        confidence_threshold: float = CNN_CONFIDENCE_THRESHOLD,
    ) -> None:
        self.model_path = Path(model_path)
        if not self.model_path.exists():
            raise FileNotFoundError(f"CNN model not found: {self.model_path}")

        self.model = load_model(self.model_path)
        self.class_names = class_names or CNN_CLASSES
        self.confidence_threshold = confidence_threshold
        self.preprocessor = ImagePreprocessor()
        logger.info("CNNService loaded from %s", self.model_path)

    @classmethod
    def get_instance(cls) -> "CNNService":
        """Lazy singleton to avoid reloading model on every request."""
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def predict(self, image_source: Union[str, Path, bytes]) -> dict:
        """Run inference on one image and return a structured result."""
        batch = self.preprocessor.preprocess(image_source)
        probs = self.model.predict(batch, verbose=0)[0]

        idx = int(np.argmax(probs))
        confidence = float(probs[idx])
        label = (
            self.class_names[idx]
            if confidence >= self.confidence_threshold
            else "unknown"
        )

        return {
            "label": label,
            "confidence": round(confidence, 4),
            "probabilities": {
                cls_name: round(float(p), 4)
                for cls_name, p in zip(self.class_names, probs)
            },
            "is_confident": confidence >= self.confidence_threshold,
        }