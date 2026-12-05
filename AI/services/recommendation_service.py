"""Recommendation service: map waste category → reusable products."""
from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Union

from config import PRODUCTS_JSON_PATH, RECOMMENDATION_TOP_N

logger = logging.getLogger(__name__)


class RecommendationService:
    """Simple rule-based recommender backed by products.json."""

    _instance: "RecommendationService | None" = None

    def __init__(
        self,
        products_path: Union[str, Path] = PRODUCTS_JSON_PATH,
        top_n: int = RECOMMENDATION_TOP_N,
    ) -> None:
        self.products_path = Path(products_path)
        if not self.products_path.exists():
            raise FileNotFoundError(
                f"Products file not found: {self.products_path}"
            )
        self.top_n = top_n

        with self.products_path.open("r", encoding="utf-8") as f:
            self._products: list[dict] = json.load(f)

        logger.info(
            "RecommendationService loaded %d products", len(self._products)
        )

    @classmethod
    def get_instance(cls) -> "RecommendationService":
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def recommend(self, category: str, top_n: int | None = None) -> list[dict]:
        """Return top-N products matching the given waste category."""
        top_n = top_n or self.top_n
        category = category.lower().strip()

        matched = [
            p for p in self._products
            if category in [c.lower() for c in p.get("categories", [])]
        ]
        # Sort by rating/score if available
        matched.sort(key=lambda p: p.get("score", 0), reverse=True)
        return matched[:top_n]