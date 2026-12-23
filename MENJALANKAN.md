# Menjalankan EcoCycle (3 terminal + aplikasi)

1. ML: `cd ml-service && pip install -r requirements.txt && uvicorn app.main:app --port 8001`
2. API (buat database `ecocycle` dulu): `cd backend && composer install && cp .env.example .env && php artisan key:generate && php artisan migrate --seed && php artisan serve --host=0.0.0.0`
3. Antrean (wajib, tanpa ini scan tertahan): `cd backend && php artisan queue:work`
4. Aplikasi: `cd EcoCycle-mobile && flutter pub get && flutter run`
   HP fisik: tambahkan `--dart-define=API_BASE_URL=http://IP_LAPTOP:8000/api/v1`
