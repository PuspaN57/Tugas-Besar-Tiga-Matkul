"""Preprocessing tabular untuk Random Forest: encode jenis, scale angka."""
from __future__ import annotations

import pandas as pd


class TabularPreprocessor:
    """Mengubah input mentah menjadi 1 baris fitur sesuai urutan training."""

    def __init__(self, scaler, le_jenis, feature_names, num_features) -> None:
        self.scaler = scaler
        self.le_jenis = le_jenis
        self.feature_names = list(feature_names)
        self.num_features = list(num_features)

    @property
    def jenis_options(self) -> list[str]:
        return [str(c) for c in self.le_jenis.classes_]

    def build_frame(self, payload: dict) -> pd.DataFrame:
        needed = ["jenis_sampah", *self.num_features]
        missing = [f for f in needed if f not in payload]
        if missing:
            raise ValueError(f"Missing required features: {missing}")

        jenis = str(payload["jenis_sampah"]).strip().lower()
        if jenis not in self.jenis_options:
            raise ValueError(
                f"jenis_sampah tidak dikenal: '{jenis}'. "
                f"Pilihan: {self.jenis_options}"
            )

        try:
            nums = [float(payload[f]) for f in self.num_features]
        except (TypeError, ValueError) as exc:
            raise ValueError(f"Fitur angka harus numerik: {exc}") from exc

        scaled = self.scaler.transform(
            pd.DataFrame([nums], columns=self.num_features)
        )[0]
        row = {"jenis_sampah_enc": int(self.le_jenis.transform([jenis])[0])}
        row.update(dict(zip(self.num_features, scaled)))
        return pd.DataFrame([row], columns=self.feature_names)
