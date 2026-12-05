"""Image preprocessing utilities for CNN inference.

Responsibilities:
- Load image from bytes / path
- Resize to MobileNetV2 input size
- Normalize to [-1, 1] (MobileNetV2 standard preprocess_input)
"""
from __future__ import annotations

import io
from pathlib import Path
from typing import Union

import numpy as np
from PIL import Image
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input

from config import CNN_IMG_SIZE


class ImagePreprocessor:
    """Stateless image preprocessor for MobileNetV2."""

    def __init__(self, target_size: tuple[int, int] = CNN_IMG_SIZE) -> None:
        self.target_size = target_size

    def load_image(self, source: Union[str, Path, bytes]) -> Image.Image:
        """Load an image from path or raw bytes."""
        if isinstance(source, bytes):
            img = Image.open(io.BytesIO(source))
        else:
            img = Image.open(source)

        # Ensure RGB (handle RGBA / grayscale)
        if img.mode != "RGB":
            img = img.convert("RGB")
        return img

    def preprocess(
        self, source: Union[str, Path, bytes], normalize: bool = True
    ) -> np.ndarray:
        """Return array shape (1, H, W, 3) ready for model.predict()."""
        img = self.load_image(source)
        img = img.resize(self.target_size, Image.BILINEAR)
        arr = np.asarray(img, dtype=np.float32)

        if normalize:
            arr = preprocess_input(arr)  # scales to [-1, 1]

        return np.expand_dims(arr, axis=0)