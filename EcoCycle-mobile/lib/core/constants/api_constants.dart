class ApiConstants {
  // Menggunakan IP LAN Laptop untuk HP Fisik
  // Ganti saat build: flutter run --dart-define=API_BASE_URL=http://IP:8000/api/v1
  // Nilai bawaan 10.0.2.2 = localhost laptop dilihat dari emulator Android.
  static const String baseUrl = String.fromEnvironment(
    'API_BASE_URL',
    defaultValue: identical(0, 0.0)
        ? 'http://localhost:8000/api/v1'
        : 'http://10.0.2.2:8000/api/v1',
  );

  static const Duration connectTimeout = Duration(seconds: 15);
  static const Duration receiveTimeout = Duration(seconds: 60);

  static const String tokenKey = 'ecocycle_token';
}