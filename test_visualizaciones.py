#!/usr/bin/env python3
"""
Script de prueba para verificar que todas las aplicaciones de visualizaciones funcionan correctamente
"""

import os
import sys
import pandas as pd
import importlib.util
from pathlib import Path

def test_dataset_loading():
    """Prueba que todos los datasets se cargan correctamente"""
    print("Verificando datasets...")

    datasets = {
        'marketing': 'visualizaciones/datasets/marketing.csv',
        'rrhh': 'visualizaciones/datasets/rrhh.csv',
        'customer_support': 'visualizaciones/datasets/customer_support.csv'
    }

    results = {}

    for name, path in datasets.items():
        try:
            if os.path.exists(path):
                df = pd.read_csv(path)
                results[name] = {
                    'status': '✅ OK',
                    'rows': len(df),
                    'columns': list(df.columns),
                    'date_range': None
                }

                # Check date range if there's a date column
                date_cols = [col for col in df.columns if 'fecha' in col.lower() or 'date' in col.lower()]
                if date_cols:
                    df[date_cols[0]] = pd.to_datetime(df[date_cols[0]])
                    results[name]['date_range'] = f"{df[date_cols[0]].min()} to {df[date_cols[0]].max()}"

                print(f"  {name}: OK {len(df)} registros")
            else:
                results[name] = {'status': 'Archivo no encontrado', 'path': path}
                print(f"  {name}: No encontrado en {path}")
        except Exception as e:
            results[name] = {'status': f'Error: {e}'}
            print(f"  {name}: Error - {e}")

    return results

def test_app_imports():
    """Prueba que todas las apps se pueden importar sin errores"""
    print("\n🔍 Verificando imports de aplicaciones...")

    apps = {
        'marketing_app': 'visualizaciones/apps/marketing_app.py',
        'rrhh_app': 'visualizaciones/apps/rrhh_app.py',
        'customer_support_app': 'visualizaciones/apps/customer_support_app.py'
    }

    results = {}

    for name, path in apps.items():
        try:
            if os.path.exists(path):
                # Try to load the module
                spec = importlib.util.spec_from_file_location(name, path)
                module = importlib.util.module_from_spec(spec)

                # Add path to sys.path temporarily
                app_dir = os.path.dirname(os.path.abspath(path))
                if app_dir not in sys.path:
                    sys.path.insert(0, app_dir)

                spec.loader.exec_module(module)

                results[name] = {'status': '✅ OK', 'functions': dir(module)}
                print(f"  {name}: ✅ Importado correctamente")
            else:
                results[name] = {'status': '❌ Archivo no encontrado', 'path': path}
                print(f"  {name}: ❌ No encontrado en {path}")
        except Exception as e:
            results[name] = {'status': f'❌ Error de import: {e}'}
            print(f"  {name}: ❌ Error - {e}")

    return results

def test_directory_structure():
    """Verifica que la estructura de directorios esté correcta"""
    print("\n🔍 Verificando estructura de directorios...")

    required_dirs = [
        'visualizaciones',
        'visualizaciones/datasets',
        'visualizaciones/apps',
        'visualizaciones/assets'
    ]

    required_files = [
        'visualizaciones/README.md',
        'visualizaciones/datasets/marketing.csv',
        'visualizaciones/datasets/rrhh.csv',
        'visualizaciones/datasets/customer_support.csv',
        'visualizaciones/apps/marketing_app.py',
        'visualizaciones/apps/rrhh_app.py',
        'visualizaciones/apps/customer_support_app.py'
    ]

    results = {'directories': {}, 'files': {}}

    # Check directories
    for dir_path in required_dirs:
        if os.path.exists(dir_path) and os.path.isdir(dir_path):
            results['directories'][dir_path] = '✅ OK'
            print(f"  📁 {dir_path}: ✅")
        else:
            results['directories'][dir_path] = '❌ Missing'
            print(f"  📁 {dir_path}: ❌ No encontrado")

    # Check files
    for file_path in required_files:
        if os.path.exists(file_path) and os.path.isfile(file_path):
            file_size = os.path.getsize(file_path)
            results['files'][file_path] = f'✅ OK ({file_size} bytes)'
            print(f"  📄 {file_path}: ✅ ({file_size} bytes)")
        else:
            results['files'][file_path] = '❌ Missing'
            print(f"  📄 {file_path}: ❌ No encontrado")

    return results

def test_dependencies():
    """Verifica que todas las dependencias estén instaladas"""
    print("\n🔍 Verificando dependencias...")

    required_packages = [
        'streamlit',
        'plotly',
        'pandas',
        'numpy'
    ]

    results = {}

    for package in required_packages:
        try:
            module = importlib.import_module(package)
            version = getattr(module, '__version__', 'unknown')
            results[package] = f'✅ OK (v{version})'
            print(f"  📦 {package}: ✅ v{version}")
        except ImportError:
            results[package] = '❌ Not installed'
            print(f"  📦 {package}: ❌ No instalado")

    return results

def generate_report(test_results):
    """Genera un reporte detallado de las pruebas"""
    print("\n" + "="*60)
    print("📊 REPORTE DE PRUEBAS - SECCIÓN VISUALIZACIONES")
    print("="*60)

    total_tests = 0
    passed_tests = 0

    for category, results in test_results.items():
        print(f"\n📋 {category.upper()}")
        print("-" * 40)

        if isinstance(results, dict):
            for item, status in results.items():
                print(f"  {item}: {status}")
                total_tests += 1
                if '✅' in str(status):
                    passed_tests += 1
        else:
            print(f"  {results}")

    print("\n" + "="*60)
    print(f"🎯 RESUMEN: {passed_tests}/{total_tests} pruebas pasaron")
    success_rate = (passed_tests / total_tests * 100) if total_tests > 0 else 0
    print(f"📈 Tasa de éxito: {success_rate:.1f}%")

    if success_rate >= 90:
        print("🎉 EXCELENTE - Sistema listo para demostración")
    elif success_rate >= 70:
        print("⚠️  BUENO - Algunos ajustes menores necesarios")
    else:
        print("🔧 NECESITA ATENCIÓN - Revisar errores críticos")

def main():
    """Función principal de pruebas"""
    print("Iniciando pruebas de la seccion Visualizaciones...")
    print("=" * 60)

    # Change to project directory
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    test_results = {}

    # Run all tests
    test_results['dependencies'] = test_dependencies()
    test_results['directory_structure'] = test_directory_structure()
    test_results['datasets'] = test_dataset_loading()
    test_results['app_imports'] = test_app_imports()

    # Generate final report
    generate_report(test_results)

    print("\n💡 Para ejecutar los dashboards:")
    print("streamlit run visualizaciones/apps/marketing_app.py")
    print("streamlit run visualizaciones/apps/rrhh_app.py")
    print("streamlit run visualizaciones/apps/customer_support_app.py")

if __name__ == "__main__":
    main()