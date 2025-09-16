"""
Módulo para limpiar y unificar datos bibliográficos.
"""

import os
import pandas as pd

def unify_and_deduplicate(df, unique_output_path, duplicates_output_path, deduplication_column='title'):
    """
    Unifica y elimina duplicados de un DataFrame de datos bibliográficos.
    
    Args:
        df (pd.DataFrame): DataFrame con datos bibliográficos
        unique_output_path (str): Ruta para guardar entradas únicas
        duplicates_output_path (str): Ruta para guardar duplicados
        deduplication_column (str): Columna a usar para detectar duplicados
        
    Returns:
        pd.DataFrame: DataFrame con entradas únicas
    """
    if df.empty:
        print("No hay datos para procesar.")
        return df
    
    # Asegurar que el directorio de salida exista
    os.makedirs(os.path.dirname(unique_output_path), exist_ok=True)
    os.makedirs(os.path.dirname(duplicates_output_path), exist_ok=True)
    
    # Verificar si la columna de deduplicación existe
    if deduplication_column not in df.columns:
        print(f"⚠️ La columna '{deduplication_column}' no existe en los datos.")
        print(f"Columnas disponibles: {', '.join(df.columns)}")
        return df
    
    # Contar registros originales
    original_count = len(df)
    print(f"Registros originales: {original_count}")
    
    # Reemplazar valores NaN/None con cadenas vacías para evitar problemas en la deduplicación
    df = df.fillna("")
    
    # Normalizar textos en la columna de deduplicación
    if pd.api.types.is_string_dtype(df[deduplication_column]):
        df[deduplication_column] = df[deduplication_column].str.lower().str.strip()
    
    # Identificar duplicados
    duplicated_mask = df.duplicated(subset=[deduplication_column], keep='first')
    duplicates_df = df[duplicated_mask].copy()
    unique_df = df[~duplicated_mask].copy()
    
    # Contar registros después de deduplicación
    unique_count = len(unique_df)
    duplicates_count = len(duplicates_df)
    
    print(f"Registros únicos: {unique_count}")
    print(f"Duplicados eliminados: {duplicates_count}")
    
    # Si se especificaron rutas de salida, guardar los DataFrames
    if unique_output_path and unique_count > 0:
        unique_df.to_csv(unique_output_path, index=False, encoding='utf-8')
        print(f"Registros únicos guardados en: {unique_output_path}")
    
    if duplicates_output_path and duplicates_count > 0:
        duplicates_df.to_csv(duplicates_output_path, index=False, encoding='utf-8')
        print(f"Registros duplicados guardados en: {duplicates_output_path}")
    
    return unique_df