# ecocycle_app

A new Flutter project.

## Getting Started

This project is a starting point for a Flutter application.

A few resources to get you started if this is your first Flutter project:

- [Learn Flutter](https://docs.flutter.dev/get-started/learn-flutter)
- [Write your first Flutter app](https://docs.flutter.dev/get-started/codelab)
- [Flutter learning resources](https://docs.flutter.dev/reference/learning-resources)

For help getting started with Flutter development, view the
[online documentation](https://docs.flutter.dev/), which offers tutorials,
samples, guidance on mobile development, and a full API reference.

## Modul AI (folder `AI/`)

Dataset, model, dan API sudah ikut di repo, jadi cukup `git pull`.

```bash
cd AI
python -m venv .venv
.venv\Scripts\activate          # Windows  (Mac/Linux: source .venv/bin/activate)
pip install -r requirements.txt
pytest                          # jalankan tes
uvicorn app:app --reload --host 0.0.0.0
```

- `AI/model/` : model Random Forest, scaler, encoder, `meta.json` (scikit-learn 1.6.1)
- `AI/data/produk.csv` : daftar produk untuk rekomendasi
- Endpoint: `GET /` (daftar jenis sampah), `POST /predict`
