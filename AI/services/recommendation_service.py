"""Layanan rekomendasi produk dari produk.csv berdasarkan hasil prediksi."""
from __future__ import annotations

import logging
from pathlib import Path
from typing import Union

import pandas as pd

from config import PRODUCTS_CSV_PATH, RECOMMENDATION_TOP_N

logger = logging.getLogger(__name__)


def _parse_range(text: str) -> tuple[float, float]:
    lo, hi = str(text).split("-")
    return float(lo), float(hi)


class RecommendationService:
    """Mencocokkan proses olahan + kondisi sampah ke daftar produk."""

    _instance: "RecommendationService | None" = None

    def __init__(
        self,
        products_path: Union[str, Path] = PRODUCTS_CSV_PATH,
        top_n: int = RECOMMENDATION_TOP_N,
    ) -> None:
        path = Path(products_path)
        if not path.exists():
            raise FileNotFoundError(f"File produk tidak ditemukan: {path}")
        self.top_n = top_n
        self.df = pd.read_csv(path).dropna(subset=["nama_produk"])
        logger.info("RecommendationService memuat %d produk", len(self.df))

    @classmethod
    def get_instance(cls) -> "RecommendationService":
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def recommend(
        self,
        proses: str,
        jenis_sampah: str | None = None,
        kadar_air_persen: float | None = None,
        kontaminasi: float | None = None,
        top_n: int | None = None,
    ) -> list[dict]:
        """Produk dengan proses_cocok == proses, diurutkan dari yang paling cocok."""
        proses = proses.strip().lower()
        rows = []
        for r in self.df[self.df["proses_cocok"] == proses].itertuples():
            jenis_list = [j.strip() for j in str(r.jenis_cocok).split(",")]
            lo, hi = _parse_range(r.kadar_air_ideal)

            score = 0
            if jenis_sampah and jenis_sampah.strip().lower() in jenis_list:
                score += 2
            if kadar_air_persen is not None and lo <= kadar_air_persen <= hi:
                score += 1
            if kontaminasi is not None and kontaminasi <= r.kontaminasi_max:
                score += 1

            rows.append({
                "nama_produk": r.nama_produk,
                "deskripsi": r.deskripsi,
                "proses_cocok": r.proses_cocok,
                "jenis_cocok": jenis_list,
                "kadar_air_ideal": r.kadar_air_ideal,
                "kontaminasi_max": float(r.kontaminasi_max),
                "skor_kecocokan": score,
            })

        rows.sort(key=lambda x: x["skor_kecocokan"], reverse=True)
        return rows[: (top_n or self.top_n)]
