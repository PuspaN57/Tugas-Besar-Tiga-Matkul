"""Tabular preprocessing for Random Forest inference."""
from __future__ import annotations

from typing import Sequence

import numpy as np
import pandas as pd

from config import RF_FEATURES


class TabularPreprocessor:
    """Builds and validates feature vectors for Random Forest."""

    def __init__(self, feature_names: Sequence[str] = RF_FEATURES) -> None:
        self.feature_names = list(feature_names)

    def build_frame(self, payload: dict) -> pd.DataFrame:
        """Validate payload and return a 1-row DataFrame in the right order."""
        missing = [f for f in self.feature_names if f not in payload]
        if missing:
            raise ValueError(f"Missing required features: {missing}")

        try:
            row = {f: float(payload[f]) for f in self.feature_names}
        except (TypeError, ValueError) as exc:
            raise ValueError(f"All features must be numeric: {exc}") from exc

        return pd.DataFrame([row], columns=self.feature_names)

    def to_array(self, payload: dict) -> np.ndarray:
        return self.build_frame(payload).to_numpy(dtype=np.float32)