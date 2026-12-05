"""Model evaluation utilities (CNN + RF)."""
from __future__ import annotations

from typing import Sequence

import numpy as np
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
)


def evaluate_classifier(
    y_true: Sequence,
    y_pred: Sequence,
    class_names: Sequence[str] | None = None,
) -> dict:
    """Return a dict of standard classification metrics."""
    y_true = np.asarray(y_true)
    y_pred = np.asarray(y_pred)

    return {
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "report": classification_report(
            y_true, y_pred, target_names=class_names, output_dict=True
        ),
        "confusion_matrix": confusion_matrix(y_true, y_pred).tolist(),
    }