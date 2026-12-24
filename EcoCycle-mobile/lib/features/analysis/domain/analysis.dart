class AnalysisResult {
  final String alternative;
  final double confidence;
  final List<String> products;
  const AnalysisResult(this.alternative, this.confidence, this.products);
}

abstract class AnalysisRepository {
  Future<AnalysisResult> analyze(
      String type, double weight, double moisture, double contamination);
}

class AnalyzeWaste {
  final AnalysisRepository repository;
  const AnalyzeWaste(this.repository);

  Future<AnalysisResult> call(
          String type, double weight, double moisture, double contamination) =>
      repository.analyze(type, weight, moisture, contamination);
}
