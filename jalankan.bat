@echo off
cd /d "%~dp0"
if not exist AI\.venv python -m venv AI\.venv
AI\.venv\Scripts\python.exe -m pip install -q -r AI\requirements.txt
start "AI-FOTO" /d ml-service cmd /k .venv\Scripts\python.exe -m uvicorn app.main:app --port 8001
start "AI-ANALISIS" /d AI cmd /k .venv\Scripts\python.exe -m uvicorn app:app --host 0.0.0.0 --port 8002
start "SERVER" /d backend cmd /k php artisan serve --host=0.0.0.0 --port=8010
start "ANTREAN" /d backend cmd /k php artisan queue:work
timeout /t 8
cd EcoCycle-mobile
call flutter pub get
if "%1"=="android" goto android
call flutter run -d chrome --dart-define=API_BASE_URL=http://127.0.0.1:8010/api/v1 --dart-define=AI_BASE_URL=http://127.0.0.1:8002
goto :eof
:android
call flutter run --dart-define=API_BASE_URL=http://10.0.2.2:8010/api/v1 --dart-define=AI_BASE_URL=http://10.0.2.2:8002
