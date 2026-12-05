"""Unit tests for RandomForestService."""
from unittest.mock import MagicMock, patch

import numpy as np
import pytest


@patch("services.random_forest_service.pickle.load")
@patch("pathlib.Path.exists", return_value=True)
def test_predict_returns_category(_exists, mock_pickle_load):
    fake_model = MagicMock()
    fake_model.predict.return_value = np.array(["plastic"])
    fake_model.predict_proba.return_value = np.array([[0.1, 0.7, 0.2]])
    fake_model.classes_ = np.array(["metal", "plastic", "paper"])
    mock_pickle_load.return_value = fake_model

    from services.random_forest_service import RandomForestService
    RandomForestService._instance = None
    service = RandomForestService(model_path="dummy.pkl")

    payload = {
        "weight_kg": 1.2,
        "volume_liter": 3.5,
        "moisture_percent": 10,
        "calorific_value": 4000,
        "recyclable_ratio": 0.8,
        "biodegradable_ratio": 0.2,
    }
    result = service.predict(payload)

    assert result["category"] == "plastic"
    assert "probabilities" in result
    assert result["confidence"] == 0.7


def test_missing_feature_raises():
    from preprocessing.tabular_preprocessor import TabularPreprocessor
    pre = TabularPreprocessor()
    with pytest.raises(ValueError, match="Missing required features"):
        pre.build_frame({"weight_kg": 1.0})