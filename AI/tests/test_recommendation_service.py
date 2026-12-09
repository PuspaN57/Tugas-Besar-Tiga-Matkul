from services.recommendation_service import RecommendationService


def test_recommend_by_proses():
    svc = RecommendationService()
    hasil = svc.recommend("kompos", jenis_sampah="daun", kadar_air_persen=50, kontaminasi=0.1)
    assert hasil and all(h["proses_cocok"] == "kompos" for h in hasil)
    skor = [h["skor_kecocokan"] for h in hasil]
    assert skor == sorted(skor, reverse=True)


def test_proses_tanpa_produk():
    assert RecommendationService().recommend("tidak_layak") == []
