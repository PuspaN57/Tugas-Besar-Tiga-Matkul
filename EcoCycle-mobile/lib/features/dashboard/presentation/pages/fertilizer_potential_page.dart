import 'package:flutter/material.dart';

class FertilizerPotentialPage extends StatelessWidget {
  const FertilizerPotentialPage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: const Color(0xFFF5F7FA),
      appBar: AppBar(
        title: const Text('Potensi Pupuk', style: TextStyle(fontWeight: FontWeight.bold)),
        backgroundColor: const Color(0xFF2E7D32),
        foregroundColor: Colors.white,
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(24.0),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Container(
              padding: const EdgeInsets.all(20),
              decoration: BoxDecoration(
                color: Colors.orange.withValues(alpha: 0.1),
                borderRadius: BorderRadius.circular(20),
                border: Border.all(color: Colors.orange.withValues(alpha: 0.3)),
              ),
              child: Column(
                children: [
                  const Icon(Icons.compost, size: 64, color: Colors.orange),
                  const SizedBox(height: 16),
                  const Text(
                    'Total Potensi Pupuk',
                    style: TextStyle(fontSize: 16, color: Colors.grey, fontWeight: FontWeight.w500),
                  ),
                  const SizedBox(height: 8),
                  // Angka ini bisa kamu ganti sesuai data dari API jika mau dinamis
                  const Text(
                    '1 kg',
                    style: TextStyle(fontSize: 32, fontWeight: FontWeight.bold, color: Colors.orange),
                  ),
                ],
              ),
            ),
            const SizedBox(height: 24),
            const Text(
              'Apa itu Potensi Pupuk?',
              style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold),
            ),
            const SizedBox(height: 8),
            const Text(
              'Potensi pupuk adalah perkiraan jumlah kompos atau pupuk organik yang bisa dihasilkan dari sampah organik yang sudah kamu kumpulkan dan scan. Sampah basah seperti sisa makanan dan sayuran sangat baik untuk dijadikan kompos.',
              style: TextStyle(color: Colors.black87, height: 1.5),
            ),
            const SizedBox(height: 24),
            const Text(
              'Tips Mengolah Sampah Menjadi Pupuk',
              style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold),
            ),
            const SizedBox(height: 12),
            _buildTipRow('1', 'Pisahkan sampah organik (sisa makanan, sayur, buah) dari sampah plastik.'),
            _buildTipRow('2', 'Cacah sampah organik menjadi bagian kecil agar cepat terurai.'),
            _buildTipRow('3', 'Campur dengan tanah dan masukkan ke dalam komposter atau wadah tertutup.'),
            _buildTipRow('4', 'Aduk secara berkala dan jaga kelembapan. Dalam 4-6 minggu, pupuk kompos siap digunakan.'),
            const SizedBox(height: 32),
          ],
        ),
      ),
    );
  }

  Widget _buildTipRow(String number, String text) {
    return Padding(
      padding: const EdgeInsets.only(bottom: 12),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          CircleAvatar(
            radius: 12,
            backgroundColor: const Color(0xFF2E7D32),
            child: Text(number, style: const TextStyle(color: Colors.white, fontSize: 12, fontWeight: FontWeight.bold)),
          ),
          const SizedBox(width: 12),
          Expanded(child: Text(text, style: const TextStyle(color: Colors.black87))),
        ],
      ),
    );
  }
}
