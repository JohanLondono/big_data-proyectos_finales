"""
Módulo para analizar la distribución por años de publicación.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt

def analyze_years(input_file, output_dir):
    """
    Analiza la distribución de años de publicación y genera una tabla Excel.
    
    Args:
        input_file (str): Ruta al archivo CSV con datos bibliográficos
        output_dir (str): Directorio donde guardar los resultados
        
    Returns:
        str: Ruta al archivo Excel generado
    """
    print("Analizando distribución por años de publicación...")
    
    # Cargar datos
    df = pd.read_csv(input_file)
    
    if 'year' not in df.columns:
        print("⚠️ No se encontró la columna 'year' en los datos.")
        return None
    
    # Asegurar que la columna año sea de tipo numérico
    df['year'] = pd.to_numeric(df['year'], errors='coerce')
    
    # Eliminar valores no válidos
    df = df.dropna(subset=['year'])
    
    # Convertir años a enteros
    df['year'] = df['year'].astype(int)
    
    # Contar frecuencias de años
    year_counts = df['year'].value_counts().sort_index()
    
    # Crear DataFrame para el análisis
    year_df = pd.DataFrame({
        'Año': year_counts.index,
        'Cantidad de Artículos': year_counts.values
    })
    
    # Calcular porcentajes
    total_articles = year_df['Cantidad de Artículos'].sum()
    year_df['Porcentaje (%)'] = (year_df['Cantidad de Artículos'] / total_articles * 100).round(2)
    
    # Ordenar por año ascendente
    year_df = year_df.sort_values('Año').reset_index(drop=True)
    
    # Guardar como Excel
    output_file = os.path.join(output_dir, "distribucion_anios.xlsx")
    year_df.to_excel(output_file, index=False, engine='openpyxl')
    print(f"✅ Análisis de años completado. Resultados guardados en: {output_file}")
    
    # Generar gráfico
    plt.figure(figsize=(12, 6))
    plt.bar(year_df['Año'].astype(str), year_df['Cantidad de Artículos'], color='lightgreen')
    plt.xlabel('Año de Publicación')
    plt.ylabel('Cantidad de Artículos')
    plt.title('Distribución de Artículos por Año de Publicación')
    plt.xticks(rotation=45, ha='right')
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.tight_layout()
    
    # Guardar gráfico
    chart_file = os.path.join(output_dir, "distribucion_anios.png")
    plt.savefig(chart_file)
    plt.close()
    print(f"✅ Gráfico guardado en: {chart_file}")
    
    return output_file