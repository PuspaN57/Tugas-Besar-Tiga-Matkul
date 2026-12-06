class ApiConstants {
  // Menggunakan IP LAN Laptop untuk HP Fisik
  static const String baseUrl = 'http://192.168.100.176:8000/api/v1';

  static const Duration connectTimeout = Duration(seconds: 15);
  static const Duration receiveTimeout = Duration(seconds: 60);

  static const String tokenKey = 'ecocycle_token';
}