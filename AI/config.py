"""Konfigurasi terpusat untuk modul AI EcoCycle."""
from pathlib import Path

# ============ PATH ============
BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
PRODUCTS_CSV_PATH = DATA_DIR / "produk.csv"

MODEL_DIR = BASE_DIR / "model"  # nama folder sesuai isi repo: AI/model/
RF_MODEL_PATH = MODEL_DIR / "rf_model.joblib"
SCALER_PATH = MODEL_DIR / "scaler.joblib"
LE_JENIS_PATH = MODEL_DIR / "le_jenis.joblib"
LE_TARGET_PATH = MODEL_DIR / "le_target.joblib"
META_PATH = MODEL_DIR / "meta.json"

# ============ RANDOM FOREST ============
# Urutan fitur HARUS sama dengan meta.json (dibaca ulang saat runtime).
RF_FEATURES = ["jenis_sampah_enc", "berat_kg", "kadar_air_persen", "kontaminasi"]
RF_NUM_FEATURES = ["berat_kg", "kadar_air_persen", "kontaminasi"]  # yang di-scale

# ============ REKOMENDASI ============
RECOMMENDATION_TOP_N = 5

# ============ CNN (opsional, model belum ada) ============
CNN_MODEL_PATH = MODEL_DIR / "cnn" / "ecocycle_mobilenetv2.h5"
CNN_IMG_SIZE = (224, 224)
CNN_CLASSES = ["plastic", "paper", "glass", "metal", "organic", "other"]
CNN_CONFIDENCE_THRESHOLD = 0.60
