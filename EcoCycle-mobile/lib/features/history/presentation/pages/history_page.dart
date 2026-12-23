import 'package:flutter/material.dart';

class HistoryPage extends StatefulWidget {
  const HistoryPage({super.key});

  @override
  State<HistoryPage> createState() => _HistoryPageState();
}

class _HistoryPageState extends State<HistoryPage> {
  // Filter aktif: 0 = Semua, 1 = Pindai (Dapat), 2 = Tukar (Pakai)
  int _selectedFilter = 0;

  // Data Dummy (Nanti ganti dengan data dari API/Cubit)
  final List<Map<String, dynamic>> _allHistory = [
    {
      'title': 'Bibit Tanaman',
      'type': 'Tukar Koin',
      'date': '02 Des 2026, 16:00',
      'amount': '-80',
      'isPlus': false,
      'icon': Icons.local_florist,
    },
    {
      'title': 'Scan Sampah Organik',
      'type': 'Pindai Sampah',
      'date': '01 Des 2026, 10:30',
      'amount': '+10',
      'isPlus': true,
      'icon': Icons.camera_alt,
    },
    {
      'title': 'Kompos Organik Premium',
      'type': 'Tukar Koin',
      'date': '28 Nov 2026, 14:15',
      'amount': '-100',
      'isPlus': false,
      'icon': Icons.compost,
    },
    {
      'title': 'Scan Sampah Plastik',
      'type': 'Pindai Sampah',
      'date': '25 Nov 2026, 09:00',
      'amount': '+15',
      'isPlus': true,
      'icon': Icons.camera_alt,
    },
    {
      'title': 'Pakan Ternak Fermentasi',
      'type': 'Tukar Koin',
      'date': '20 Nov 2026, 11:20',
      'amount': '-120',
      'isPlus': false,
      'icon': Icons.pets,
    },
  ];

  // Fungsi untuk memfilter data berdasarkan tab yang dipilih
  List<Map<String, dynamic>> get _filteredHistory {
    if (_selectedFilter == 1) {
      return _allHistory.where((item) => item['isPlus'] == true).toList();
    } else if (_selectedFilter == 2) {
      return _allHistory.where((item) => item['isPlus'] == false).toList();
    }
    return _allHistory;
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: const Color(0xFFF5F7FA),
      appBar: AppBar(
        title: const Text(
          'Riwayat Aktivitas',
          style: TextStyle(fontWeight: FontWeight.bold, fontSize: 18),
        ),
        backgroundColor: Colors.transparent,
        elevation: 0,
        centerTitle: true,
      ),
      body: Column(
        children: [
          // --- BAGIAN FILTER (Semua / Dapat / Pakai) ---
          Padding(
            padding: const EdgeInsets.symmetric(horizontal: 16.0, vertical: 8.0),
            child: Row(
              children: [
                _buildFilterChip('Semua', 0),
                const SizedBox(width: 8),
                _buildFilterChip('Dapat Koin', 1),
                const SizedBox(width: 8),
                _buildFilterChip('Tukar Koin', 2),
              ],
            ),
          ),

          // --- BAGIAN LIST RIWAYAT ---
          Expanded(
            child: _filteredHistory.isEmpty
                ? _buildEmptyState()
                : ListView.builder(
                    padding: const EdgeInsets.all(16),
                    itemCount: _filteredHistory.length,
                    itemBuilder: (context, index) {
                      final item = _filteredHistory[index];
                      return _buildHistoryCard(item);
                    },
                  ),
          ),
        ],
      ),
    );
  }

  // Widget Tombol Filter
  Widget _buildFilterChip(String label, int index) {
    final isSelected = _selectedFilter == index;
    return Expanded(
      child: GestureDetector(
        onTap: () {
          setState(() {
            _selectedFilter = index;
          });
        },
        child: Container(
          padding: const EdgeInsets.symmetric(vertical: 10),
          decoration: BoxDecoration(
            color: isSelected ? const Color(0xFF2E7D32) : Colors.white,
            borderRadius: BorderRadius.circular(10),
            border: Border.all(
              color: isSelected ? const Color(0xFF2E7D32) : Colors.grey.shade300,
            ),
          ),
          child: Center(
            child: Text(
              label,
              style: TextStyle(
                color: isSelected ? Colors.white : Colors.black87,
                fontWeight: isSelected ? FontWeight.bold : FontWeight.normal,
                fontSize: 13,
              ),
            ),
          ),
        ),
      ),
    );
  }

  // Widget Card Item Riwayat
  Widget _buildHistoryCard(Map<String, dynamic> item) {
    final isPlus = item['isPlus'] as bool;
    final iconData = item['icon'] as IconData;

    return Container(
      margin: const EdgeInsets.only(bottom: 12),
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(16),
        boxShadow: [
          BoxShadow(
            color: Colors.grey.withValues(alpha: 0.05),
            spreadRadius: 1,
            blurRadius: 5,
            offset: const Offset(0, 2),
          ),
        ],
      ),
      child: Row(
        children: [
          // Ikon Lingkaran
          Container(
            padding: const EdgeInsets.all(12),
            decoration: BoxDecoration(
              color: isPlus ? Colors.green.withValues(alpha: 0.1) : Colors.orange.withValues(alpha: 0.1),
              shape: BoxShape.circle,
            ),
            child: Icon(
              iconData,
              color: isPlus ? Colors.green : Colors.orange,
            ),
          ),
          const SizedBox(width: 16),

          // Detail Teks
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  item['title'],
                  style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 15),
                ),
                const SizedBox(height: 4),
                Text(
                  '${item['type']} • ${item['date']}',
                  style: const TextStyle(color: Colors.grey, fontSize: 11),
                ),
              ],
            ),
          ),

          // Nominal Koin
          Text(
            '${item['amount']} Koin',
            style: TextStyle(
              fontWeight: FontWeight.bold,
              fontSize: 15,
              color: isPlus ? Colors.green : Colors.red,
            ),
          ),
        ],
      ),
    );
  }

  // Widget Tampilan Jika Kosong
  Widget _buildEmptyState() {
    return Center(
      child: Column(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          Icon(Icons.history, size: 80, color: Colors.grey.shade300),
          const SizedBox(height: 16),
          const Text(
            'Belum ada riwayat',
            style: TextStyle(fontSize: 16, fontWeight: FontWeight.bold, color: Colors.grey),
          ),
          const SizedBox(height: 4),
          const Text(
            'Aktivitas pindai dan tukar koinmu akan muncul di sini.',
            style: TextStyle(fontSize: 12, color: Colors.grey),
            textAlign: TextAlign.center,
          ),
        ],
      ),
    );
  }
}

