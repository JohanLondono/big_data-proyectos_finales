"""
Módulo para analizar la distribución por países de los autores.
"""

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from collections import Counter

def extract_author_countries(author_string):
    """
    Extrae los países de los autores basados en las afiliaciones.
    
    Args:
        author_string (str): Cadena con información de autores
        
    Returns:
        list: Lista de países identificados
    """
    # Esta es una versión simplificada. En un caso real, se necesitaría un análisis más complejo
    # basado en afiliaciones de los autores, que suelen estar en otro campo o requieren NLP.
    
    if not isinstance(author_string, str) or not author_string:
        return []
    
    # Lista de países comunes para buscar
    countries_to_search = [
        "United States", "USA", "China", "India", "UK", "United Kingdom", 
        "Germany", "Japan", "France", "Canada", "Italy", "Brazil", "Australia", 
        "Spain", "Russia", "Mexico", "Netherlands", "Switzerland", "Sweden", 
        "South Korea", "Colombia", "Argentina", "Chile", "Peru", "Venezuela"
    ]
    countries_found = []
    
    # Buscar países en el texto del autor
    for country in countries_to_search:
        if country.lower() in author_string.lower():
            countries_found.append(country)
    
    # Normalizar nombres de países (para consistencia)
    normalized_countries = []
    for country in countries_found:
        if country.lower() in ["usa", "united states", "u.s.a.", "u.s."]:
            normalized_countries.append("United States")
        elif country.lower() in ["uk", "united kingdom", "england", "great britain"]:
            normalized_countries.append("United Kingdom")
        else:
            normalized_countries.append(country)
    
    # Si no se encontraron países, usar valor por defecto
    if not normalized_countries:
        normalized_countries = ["No especificado"]
        
    return normalized_countries

def analyze_countries(input_file, output_dir):
    """
    Analiza la distribución de países de los autores y genera una tabla Excel.
    
    Args:
        input_file (str): Ruta al archivo CSV con datos bibliográficos
        output_dir (str): Directorio donde guardar los resultados
        
    Returns:
        str: Ruta al archivo Excel generado
    """
    print("Analizando distribución por países de autores...")
    
    # Cargar datos
    df = pd.read_csv(input_file)
    
    if 'author' not in df.columns:
        print("⚠️ No se encontró la columna 'author' en los datos.")
        return None
    
    # Extraer países de los autores
    print("Extrayendo países de los autores...")
    all_countries = []
    
    for _, row in df.iterrows():
        author_string = row['author']
        countries = extract_author_countries(author_string)
        all_countries.extend(countries)
    
    # Contar frecuencias de países
    country_counts = Counter(all_countries)
    
    # Crear DataFrame para el análisis
    country_df = pd.DataFrame({
        'País': list(country_counts.keys()),
        'Cantidad de Artículos': list(country_counts.values())
    })
    
    # Ordenar por cantidad descendente
    country_df = country_df.sort_values('Cantidad de Artículos', ascending=False).reset_index(drop=True)
    
    # Calcular porcentajes
    total_articles = country_df['Cantidad de Artículos'].sum()
    country_df['Porcentaje (%)'] = (country_df['Cantidad de Artículos'] / total_articles * 100).round(2)
    
    # Guardar como Excel
    output_file = os.path.join(output_dir, "distribucion_paises.xlsx")
    country_df.to_excel(output_file, index=False, engine='openpyxl')
    print(f"✅ Análisis de países completado. Resultados guardados en: {output_file}")
    
    # Generar gráfico
    plt.figure(figsize=(10, 6))
    
    # Limitar a los 10 países más frecuentes para mejor visualización
    plot_data = country_df.head(10) if len(country_df) > 10 else country_df
    
    plt.bar(plot_data['País'], plot_data['Cantidad de Artículos'], color='skyblue')
    plt.xlabel('País')
    plt.ylabel('Cantidad de Artículos')
    plt.title('Distribución de Artículos por País de Autores (Top 10)')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    
    # Guardar gráfico
    chart_file = os.path.join(output_dir, "distribucion_paises.png")
    plt.savefig(chart_file)
    plt.close()
    print(f"✅ Gráfico guardado en: {chart_file}")
    
    return output_file