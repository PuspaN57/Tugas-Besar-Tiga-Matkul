import 'package:flutter/material.dart';
import 'app/app.dart';
import 'app/router/app_router.dart';
import 'core/network/api_client.dart';
import 'core/services/service_locator.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  await setupServiceLocator();
  sl<ApiClient>().onUnauthorized = () => AppRouter.router.go('/login');
  runApp(const EcoCycleApp());
}