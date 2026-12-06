import 'package:flutter/material.dart';

class WasteDetailPage extends StatelessWidget {
  final String title;
  final String description;
  final Color themeColor;
  final IconData icon;
  final String count;

  const WasteDetailPage({
    super.key,
    required this.title,
    required this.description,
    required this.themeColor,
    required this.icon,
    required this.count,
  });

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: const Color(0xFFF5F7FA),
      appBar: AppBar(
        title: Text(title, style: const TextStyle(fontWeight: FontWeight.bold)),
        backgroundColor: themeColor,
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
                color: themeColor.withValues(alpha: 0.1),
                borderRadius: BorderRadius.circular(20),
                border: Border.all(color: themeColor.withValues(alpha: 0.3)),
              ),
              child: Column(
                children: [
                  Icon(icon, size: 64, color: themeColor),
                  const SizedBox(height: 16),
                  Text(
                    'Total ',
                    style: const TextStyle(fontSize: 16, color: Colors.grey, fontWeight: FontWeight.w500),
                  ),
                  const SizedBox(height: 8),
                  Text(
                    count,
                    style: TextStyle(fontSize: 32, fontWeight: FontWeight.bold, color: themeColor),
                  ),
                ],
              ),
            ),
            const SizedBox(height: 24),
            Text(
              'Tentang ',
              style: const TextStyle(fontSize: 18, fontWeight: FontWeight.bold),
            ),
            const SizedBox(height: 8),
            Text(
              description,
              style: const TextStyle(color: Colors.black87, height: 1.5),
            ),
            const SizedBox(height: 32),
          ],
        ),
      ),
    );
  }
}
