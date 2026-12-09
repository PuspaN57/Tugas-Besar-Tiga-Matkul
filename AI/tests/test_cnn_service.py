"""Unit tests for CNNService."""
from unittest.mock import MagicMock, patch

import io

import numpy as np
import pytest

pytest.importorskip("tensorflow")  # CNN opsional
Image = pytest.importorskip("PIL.Image")


def _fake_image_bytes() -> bytes:
    img = Image.new("RGB", (300, 300), color=(120, 80, 40))
    buf = io.BytesIO()
    img.save(buf, format="JPEG")
    return buf.getvalue()


@patch("services.cnn_service.load_model")
def test_predict_returns_expected_schema(mock_load):
    # Arrange
    fake_model = MagicMock()
    fake_model.predict.return_value = np.array(
        [[0.05, 0.80, 0.05, 0.05, 0.03, 0.02]]
    )
    mock_load.return_value = fake_model

    from services.cnn_service import CNNService
    CNNService._instance = None
    service = CNNService(model_path="dummy.h5")

    # Act
    result = service.predict(_fake_image_bytes())

    # Assert
    assert result["label"] == "paper"
    assert 0.0 <= result["confidence"] <= 1.0
    assert result["is_confident"] is True
    assert set(result["probabilities"]).issubset(set(service.class_names))


@patch("services.cnn_service.load_model")
def test_low_confidence_returns_unknown(mock_load):
    fake_model = MagicMock()
    fake_model.predict.return_value = np.array(
        [[0.20, 0.21, 0.20, 0.19, 0.10, 0.10]]
    )
    mock_load.return_value = fake_model

    from services.cnn_service import CNNService
    CNNService._instance = None
    service = CNNService(model_path="dummy.h5")

    result = service.predict(_fake_image_bytes())
    assert result["label"] == "unknown"
    assert result["is_confident"] is False