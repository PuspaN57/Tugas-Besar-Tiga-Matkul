import 'package:dio/dio.dart';
import 'package:flutter/foundation.dart';
import '../domain/analysis.dart';

class AnalysisRemoteDataSource {
  static const _url = String.fromEnvironment('AI_BASE_URL');
  final Dio _dio = Dio(BaseOptions(
    baseUrl: _url.isNotEmpty
        ? _url
        : (kIsWeb ? 'http://localhost:8002' : 'http://10.0.2.2:8002'),
    connectTimeout: const Duration(seconds: 15),
  ));

  Future<List<String>> types() async =>
      List<String>.from((await _dio.get('/')).data['jenis_sampah']);

  Future<Map<String, dynamic>> predict(Map<String, dynamic> body) async =>
      Map<String, dynamic>.from((await _dio.post('/predict', data: body)).data);
}

class AnalysisRepositoryImpl implements AnalysisRepository {
  final AnalysisRemoteDataSource source;
  AnalysisRepositoryImpl(this.source);

  @override
  Future<AnalysisResult> analyze(
      String type, double weight, double moisture, double contamination) async {
    final json = await source.predict({
      'jenis_sampah': type,
      'berat_kg': weight,
      'kadar_air_persen': moisture,
      'kontaminasi': contamination,
    });
    return AnalysisResult(
      json['alternatif'] as String,
      (json['keyakinan'] as num).toDouble(),
      [for (final p in json['produk'] as List) '${p['nama_produk']}'],
    );
  }
}
