"""Centralized configuration for EcoCycle AI module."""
from pathlib import Path

# ============ BASE PATHS ============
BASE_DIR = Path(__file__).resolve().parent

DATASETS_DIR = BASE_DIR / "datasets"
CLASSIFICATION_DIR = DATASETS_DIR / "classification"
WASTE_CHAR_DIR = DATASETS_DIR / "waste_characteristics"

MODELS_DIR = BASE_DIR / "models"
CNN_MODEL_PATH = MODELS_DIR / "cnn" / "ecocycle_mobilenetv2.h5"
RF_MODEL_PATH = MODELS_DIR / "random_forest" / "rf_model.pkl"

DATA_DIR = BASE_DIR / "data"
PRODUCTS_JSON_PATH = DATA_DIR / "products.json"

# ============ CNN CONFIG ============
CNN_IMG_SIZE = (224, 224)          # MobileNetV2 default input
CNN_CLASSES = [
    "plastic",
    "paper",
    "glass",
    "metal",
    "organic",
    "other",
]
CNN_CONFIDENCE_THRESHOLD = 0.60    # di bawah ini → "unknown"

# ============ RANDOM FOREST CONFIG ============
RF_FEATURES = [
    "weight_kg",
    "volume_liter",
    "moisture_percent",
    "calorific_value",
    "recyclable_ratio",
    "biodegradable_ratio",
]
RF_TARGET = "category"   # sesuaikan dengan kolom target CSV-mu

# ============ RECOMMENDATION CONFIG ============
RECOMMENDATION_TOP_N = 5