"""
Script principal para el análisis bibliográfico de artículos científicos.
Este proyecto procesa archivos BIB, genera análisis estadísticos y extrae características comunes.

Funcionalidades:
1. Procesamiento de archivos BIB a CSV
2. Análisis de distribución por países de autores
3. Análisis de distribución por años de publicación
4. Identificación de características comunes en artículos
"""

import os
import sys
import argparse

# Asegurar que los módulos del proyecto sean accesibles
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Importaciones para procesamiento de datos
from src.processing.data_reader import load_and_normalize_bib_files
from src.processing.data_cleaner import unify_and_deduplicate

# Importaciones para análisis
from src.analysis.country_analysis import analyze_countries
from src.analysis.year_analysis import analyze_years
from src.analysis.common_features import analyze_common_features

# Constantes globales
RAW_DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "raw")
PROCESSED_DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "processed")
RESULTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")
UNIQUE_ENTRIES_FILE = os.path.join(PROCESSED_DATA_DIR, "unique_entries.csv")
DUPLICATE_ENTRIES_FILE = os.path.join(PROCESSED_DATA_DIR, "duplicate_entries.csv")

def ensure_directories():
    """Asegura que existan los directorios necesarios para el proyecto."""
    directories = [
        RAW_DATA_DIR,
        PROCESSED_DATA_DIR,
        RESULTS_DIR
    ]
    
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"Directorio '{directory}' creado.")

def process_data():
    """
    Procesa los archivos BIB descargados y crea archivos CSV con los datos procesados.
    """
    print("\n=== PROCESAMIENTO DE ARCHIVOS BIBLIOGRÁFICOS ===")
    
    # 1. Verificar que existan archivos para procesar
    print("\n[Paso 1/2] Buscando archivos BIB en el directorio de datos...")
    if not os.path.exists(RAW_DATA_DIR):
        os.makedirs(RAW_DATA_DIR)
        print(f"⚠️ El directorio {RAW_DATA_DIR} no existía y ha sido creado.")
        print("Por favor, coloque archivos BIB en este directorio y ejecute nuevamente.")
        return
        
    bib_files = [f for f in os.listdir(RAW_DATA_DIR) if f.endswith('.bib')]
    if not bib_files:
        print(f"⚠️ No se encontraron archivos BIB en {RAW_DATA_DIR}.")
        print("Por favor, coloque archivos BIB en este directorio y ejecute nuevamente.")
        return
        
    print(f"✅ Se encontraron {len(bib_files)} archivos BIB para procesar.")
    
    # 2. Cargar y normalizar los datos
    print("\n[Paso 2/2] Leyendo y procesando archivos BIB...")
    raw_dataframe = load_and_normalize_bib_files(RAW_DATA_DIR)

    # 3. Unificar, deduplicar y guardar los resultados
    if not raw_dataframe.empty:
        print("\n[Paso 3/3] Unificando datos y eliminando duplicados...")
        unify_and_deduplicate(
            df=raw_dataframe,
            unique_output_path=UNIQUE_ENTRIES_FILE,
            duplicates_output_path=DUPLICATE_ENTRIES_FILE,
            deduplication_column='title'
        )
        print(f"\n✅ Procesamiento completado. Archivos guardados en {PROCESSED_DATA_DIR}")
    else:
        print("\n❌ No se pudieron procesar los archivos BIB.")

def check_csv_exists():
    """Verifica si existe el archivo CSV procesado."""
    if not os.path.exists(UNIQUE_ENTRIES_FILE):
        print(f"\n⚠️ El archivo {UNIQUE_ENTRIES_FILE} no existe.")
        print("Primero debes procesar los datos bibliográficos.")
        return False
    return True

def run_country_analysis():
    """
    Ejecuta el análisis de distribución por países basado en nacionalidades de autores.
    """
    print("\n=== ANÁLISIS DE DISTRIBUCIÓN POR PAÍSES ===")
    
    if not check_csv_exists():
        return
        
    # Ejecutar análisis de países
    try:
        analyze_countries(UNIQUE_ENTRIES_FILE, RESULTS_DIR)
    except Exception as e:
        print(f"\n❌ Error durante el análisis de países: {e}")

def run_year_analysis():
    """
    Ejecuta el análisis de distribución por años de publicación.
    """
    print("\n=== ANÁLISIS DE DISTRIBUCIÓN POR AÑOS ===")
    
    if not check_csv_exists():
        return
        
    # Ejecutar análisis de años
    try:
        analyze_years(UNIQUE_ENTRIES_FILE, RESULTS_DIR)
    except Exception as e:
        print(f"\n❌ Error durante el análisis de años: {e}")

def run_common_features():
    """
    Ejecuta el análisis de características comunes en los artículos.
    """
    print("\n=== ANÁLISIS DE CARACTERÍSTICAS COMUNES ===")
    
    if not check_csv_exists():
        return
        
    # Ejecutar análisis de características comunes
    try:
        analyze_common_features(UNIQUE_ENTRIES_FILE, RESULTS_DIR)
    except Exception as e:
        print(f"\n❌ Error durante el análisis de características comunes: {e}")

def show_menu():
    """
    Muestra el menú principal y maneja la selección del usuario.
    """
    while True:
        print("\n" + "="*60)
        print("  SISTEMA DE ANÁLISIS BIBLIOGRÁFICO")
        print("="*60)
        print("\nSeleccione una opción:")
        print("1. Procesar archivos bibliográficos (BIB a CSV)")
        print("2. Análisis de distribución por países")
        print("3. Análisis de distribución por años")
        print("4. Análisis de características comunes")
        print("5. Ejecutar todos los análisis")
        print("0. Salir")
        
        try:
            choice = int(input("\nSelección: "))
            
            if choice == 0:
                print("\n¡Hasta pronto!")
                break
            elif choice == 1:
                process_data()
            elif choice == 2:
                run_country_analysis()
            elif choice == 3:
                run_year_analysis()
            elif choice == 4:
                run_common_features()
            elif choice == 5:
                process_data()
                run_country_analysis()
                run_year_analysis()
                run_common_features()
                print("\n✅ Todos los análisis han sido ejecutados.")
            else:
                print("\n❌ Opción no válida. Por favor, seleccione una opción del menú.")
                
        except ValueError:
            print("\n❌ Por favor, ingrese un número válido.")
            
        except KeyboardInterrupt:
            print("\n\n¡Operación cancelada por el usuario!")
            break
            
        input("\nPresione Enter para volver al menú principal...")

def main():
    """
    Función principal que maneja los argumentos de línea de comandos
    o muestra el menú interactivo.
    """
    # Asegurar que los directorios existan
    ensure_directories()
    
    parser = argparse.ArgumentParser(description='Sistema de Análisis Bibliográfico')
    
    parser.add_argument('--mode', type=str, 
                      choices=['process', 'countries', 'years', 'features', 'all'],
                      help='Modo de ejecución: procesar datos, análisis de países, años, características, o todo')
    
    args = parser.parse_args()
    
    # Si se especifica un modo, ejecutar directamente esa funcionalidad
    if args.mode:
        if args.mode == 'process':
            process_data()
        elif args.mode == 'countries':
            run_country_analysis()
        elif args.mode == 'years':
            run_year_analysis()
        elif args.mode == 'features':
            run_common_features()
        elif args.mode == 'all':
            process_data()
            run_country_analysis()
            run_year_analysis()
            run_common_features()
            print("\n✅ Todos los análisis han sido ejecutados.")
    else:
        # Si no hay argumentos, mostrar el menú interactivo
        show_menu()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nOperación cancelada por el usuario.")
    except Exception as e:
        print(f"\nError inesperado: {e}")