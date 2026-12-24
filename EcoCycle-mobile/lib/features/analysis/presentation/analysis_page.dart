import 'package:flutter/material.dart';
import 'package:flutter_bloc/flutter_bloc.dart';
import '../data/analysis_repository_impl.dart';
import '../domain/analysis.dart';

abstract class AnalysisState {}

class AnalysisInitial extends AnalysisState {}

class AnalysisLoading extends AnalysisState {}

class AnalysisSuccess extends AnalysisState {
  final AnalysisResult result;
  AnalysisSuccess(this.result);
}

class AnalysisError extends AnalysisState {}

class AnalysisCubit extends Cubit<AnalysisState> {
  final AnalyzeWaste analyzeWaste;
  AnalysisCubit(this.analyzeWaste) : super(AnalysisInitial());

  Future<void> run(String type, double weight, double moisture, double dirt) async {
    emit(AnalysisLoading());
    try {
      emit(AnalysisSuccess(await analyzeWaste(type, weight, moisture, dirt)));
    } catch (_) {
      emit(AnalysisError());
    }
  }
}

class AnalysisPage extends StatefulWidget {
  const AnalysisPage({super.key});
  @override
  State<AnalysisPage> createState() => _AnalysisPageState();
}

class _AnalysisPageState extends State<AnalysisPage> {
  final _source = AnalysisRemoteDataSource();
  late final _types = _source.types();
  late final _cubit =
      AnalysisCubit(AnalyzeWaste(AnalysisRepositoryImpl(_source)));
  final _weight = TextEditingController(text: '1');
  String? _type;
  double _moisture = 60, _dirt = 0.1;

  @override
  void dispose() {
    _cubit.close();
    _weight.dispose();
    super.dispose();
  }

  void _submit() {
    final weight = double.tryParse(_weight.text.replaceAll(',', '.'));
    if (_type == null || weight == null || weight <= 0) {
      ScaffoldMessenger.of(context).showSnackBar(const SnackBar(
          content: Text('Pilih jenis sampah dan isi berat lebih dari 0')));
      return;
    }
    _cubit.run(_type!, weight, _moisture, _dirt);
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Analisis Pengolahan')),
      body: FutureBuilder<List<String>>(
        future: _types,
        builder: (context, snap) {
          if (snap.hasError) {
            return const Center(child: Text('Layanan AI (port 8002) belum jalan'));
          }
          if (!snap.hasData) {
            return const Center(child: CircularProgressIndicator());
          }
          return ListView(padding: const EdgeInsets.all(20), children: [
            DropdownButtonFormField<String>(
              decoration: const InputDecoration(labelText: 'Jenis sampah'),
              items: [
                for (final t in snap.data!)
                  DropdownMenuItem(value: t, child: Text(t.replaceAll('_', ' ')))
              ],
              onChanged: (v) => _type = v,
            ),
            TextField(
              controller: _weight,
              keyboardType: TextInputType.number,
              decoration: const InputDecoration(labelText: 'Berat (kg)'),
            ),
            const SizedBox(height: 16),
            Text('Kadar air: ${_moisture.round()}%'),
            Slider(
                value: _moisture,
                max: 100,
                onChanged: (v) => setState(() => _moisture = v)),
            Text('Kontaminasi: ${(_dirt * 100).round()}%'),
            Slider(value: _dirt, onChanged: (v) => setState(() => _dirt = v)),
            ElevatedButton(onPressed: _submit, child: const Text('Analisis')),
            const SizedBox(height: 16),
            BlocBuilder<AnalysisCubit, AnalysisState>(
              bloc: _cubit,
              builder: (context, state) {
                if (state is AnalysisLoading) {
                  return const Center(child: CircularProgressIndicator());
                }
                if (state is AnalysisError) {
                  return const Text('Analisis gagal. Coba lagi.');
                }
                if (state is! AnalysisSuccess) return const SizedBox();
                final r = state.result;
                return Card(
                  child: ListTile(
                    title: Text(r.alternative.replaceAll('_', ' ')),
                    subtitle: Text(
                        'Keyakinan ${(r.confidence * 100).toStringAsFixed(1)}%\n'
                        'Produk: ${r.products.isEmpty ? '-' : r.products.join(', ')}'),
                  ),
                );
              },
            ),
          ]);
        },
      ),
    );
  }
}
