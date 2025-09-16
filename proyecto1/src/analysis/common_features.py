"""
Módulo para analizar características comunes en los artículos científicos.
"""

import os
import pandas as pd
import re
from collections import Counter
import matplotlib.pyplot as plt
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# Descargar recursos de NLTK si no existen
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

def extract_keywords(text):
    """
    Extrae palabras clave significativas de un texto.
    
    Args:
        text (str): Texto para analizar
        
    Returns:
        list: Lista de palabras clave encontradas
    """
    if not isinstance(text, str) or not text:
        return []
    
    # Tokenizar el texto
    tokens = word_tokenize(text.lower())
    
    # Eliminar stopwords y palabras cortas
    stop_words = set(stopwords.words('english'))
    keywords = [word for word in tokens if word.isalpha() and word not in stop_words and len(word) > 3]
    
    return keywords

def extract_algorithms(abstract):
    """
    Extrae nombres de algoritmos mencionados en el texto.
    
    Args:
        abstract (str): Texto del abstract
        
    Returns:
        list: Lista de algoritmos encontrados
    """
    if not isinstance(abstract, str) or not abstract:
        return []
    
    # Lista de algoritmos comunes para buscar
    common_algorithms = [
        'machine learning', 'deep learning', 'neural network', 'cnn', 'rnn', 'lstm',
        'random forest', 'svm', 'support vector machine', 'k-means', 'kmeans',
        'decision tree', 'naive bayes', 'gradient boosting', 'xgboost', 'lightgbm',
        'clustering', 'classification', 'regression', 'reinforcement learning',
        'genetic algorithm', 'knn', 'k-nearest neighbors', 'pca', 'principal component analysis',
        'linear regression', 'logistic regression', 'backpropagation'
    ]
    
    found_algorithms = []
    abstract_lower = abstract.lower()
    
    for algo in common_algorithms:
        if algo in abstract_lower:
            found_algorithms.append(algo)
    
    return found_algorithms

def extract_software(abstract):
    """
    Extrae nombres de software mencionados en el texto.
    
    Args:
        abstract (str): Texto del abstract
        
    Returns:
        list: Lista de software encontrado
    """
    if not isinstance(abstract, str) or not abstract:
        return []
    
    # Lista de software común en investigación
    common_software = [
        'python', 'r', 'matlab', 'tensorflow', 'pytorch', 'scikit-learn',
        'sklearn', 'keras', 'spss', 'sas', 'stata', 'weka', 'hadoop',
        'spark', 'tableau', 'power bi', 'excel', 'jupyter', 'pandas',
        'numpy', 'scipy', 'opencv', 'nltk', 'spacy', 'huggingface', 
        'transformers', 'caffe', 'theano', 'mxnet', 'cntk', 'jax'
    ]
    
    found_software = []
    abstract_lower = abstract.lower()
    
    for sw in common_software:
        if sw in abstract_lower:
            found_software.append(sw)
    
    return found_software

def extract_data_types(abstract):
    """
    Extrae tipos de datos mencionados en el texto.
    
    Args:
        abstract (str): Texto del abstract
        
    Returns:
        list: Lista de tipos de datos encontrados
    """
    if not isinstance(abstract, str) or not abstract:
        return []
    
    # Lista de tipos de datos comunes
    common_data_types = [
        'image', 'images', 'text', 'audio', 'video', 'time series',
        'sensor data', 'social media', 'survey', 'questionnaire',
        'structured data', 'unstructured data', 'graph', 'network',
        'tabular data', 'database', 'big data'
    ]
    
    found_data_types = []
    abstract_lower = abstract.lower()
    
    for dt in common_data_types:
        if dt in abstract_lower:
            found_data_types.append(dt)
    
    return found_data_types

def extract_data_size(abstract):
    """
    Extrae menciones de tamaño de datos del texto.
    
    Args:
        abstract (str): Texto del abstract
        
    Returns:
        list: Menciones de tamaño de datos
    """
    if not isinstance(abstract, str) or not abstract:
        return []
    
    # Patrones para encontrar menciones de tamaño de datos
    size_patterns = [
        r'\d+\s*(?:GB|MB|KB|TB|samples|instances|participants|subjects|records|observations)',
        r'(?:large|big|small|massive)\s+(?:dataset|data set|sample|corpus)',
        r'dataset\s+of\s+\d+',
        r'\d+\s+(?:participants|subjects|users|records|samples)'
    ]
    
    found_sizes = []
    
    for pattern in size_patterns:
        matches = re.findall(pattern, abstract, re.IGNORECASE)
        found_sizes.extend(matches)
    
    return found_sizes

def analyze_common_features(input_file, output_dir):
    """
    Analiza características comunes en los artículos y genera un informe.
    
    Args:
        input_file (str): Ruta al archivo CSV con datos bibliográficos
        output_dir (str): Directorio donde guardar los resultados
        
    Returns:
        str: Ruta al archivo Excel generado
    """
    print("Analizando características comunes en los artículos...")
    
    # Cargar datos
    df = pd.read_csv(input_file)
    
    if 'abstract' not in df.columns:
        print("⚠️ No se encontró la columna 'abstract' en los datos.")
        return None
    
    # Inicializar contadores
    all_algorithms = []
    all_software = []
    all_data_types = []
    all_data_sizes = []
    
    # Analizar cada abstract
    print("Extrayendo características de los abstracts...")
    for _, row in df.iterrows():
        abstract = row['abstract']
        
        # Extraer características
        algorithms = extract_algorithms(abstract)
        software = extract_software(abstract)
        data_types = extract_data_types(abstract)
        data_sizes = extract_data_size(abstract)
        
        # Agregar a las listas generales
        all_algorithms.extend(algorithms)
        all_software.extend(software)
        all_data_types.extend(data_types)
        all_data_sizes.extend(data_sizes)
    
    # Contar frecuencias
    algorithm_counts = Counter(all_algorithms)
    software_counts = Counter(all_software)
    data_type_counts = Counter(all_data_types)
    
    # Crear DataFrames para cada categoría
    algo_df = pd.DataFrame({
        'Algoritmo': list(algorithm_counts.keys()),
        'Frecuencia': list(algorithm_counts.values())
    }).sort_values('Frecuencia', ascending=False)
    
    sw_df = pd.DataFrame({
        'Software': list(software_counts.keys()),
        'Frecuencia': list(software_counts.values())
    }).sort_values('Frecuencia', ascending=False)
    
    dt_df = pd.DataFrame({
        'Tipo de Datos': list(data_type_counts.keys()),
        'Frecuencia': list(data_type_counts.values())
    }).sort_values('Frecuencia', ascending=False)
    
    # Crear un Excel con múltiples hojas
    output_file = os.path.join(output_dir, "caracteristicas_comunes.xlsx")
    
    with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
        algo_df.to_excel(writer, sheet_name='Algoritmos', index=False)
        sw_df.to_excel(writer, sheet_name='Software', index=False)
        dt_df.to_excel(writer, sheet_name='Tipos de Datos', index=False)
        
        # Agregar hoja con ejemplos de tamaños de datos
        pd.DataFrame({'Menciones de Tamaño de Datos': all_data_sizes}).to_excel(
            writer, sheet_name='Tamaños de Datos', index=False)
    
    print(f"✅ Análisis de características comunes completado. Resultados guardados en: {output_file}")
    
    # Generar gráficos
    create_feature_charts(algo_df, sw_df, dt_df, output_dir)
    
    return output_file

def create_feature_charts(algo_df, sw_df, dt_df, output_dir):
    """
    Crea gráficos para visualizar las características comunes.
    
    Args:
        algo_df (pd.DataFrame): DataFrame de algoritmos
        sw_df (pd.DataFrame): DataFrame de software
        dt_df (pd.DataFrame): DataFrame de tipos de datos
        output_dir (str): Directorio donde guardar los gráficos
    """
    # Gráfico de algoritmos (top 10)
    if not algo_df.empty:
        plt.figure(figsize=(10, 6))
        top_algos = algo_df.head(10) if len(algo_df) > 10 else algo_df
        plt.bar(top_algos['Algoritmo'], top_algos['Frecuencia'], color='coral')
        plt.xlabel('Algoritmo')
        plt.ylabel('Frecuencia')
        plt.title('Algoritmos más utilizados')
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, "algoritmos_comunes.png"))
        plt.close()
    
    # Gráfico de software (top 10)
    if not sw_df.empty:
        plt.figure(figsize=(10, 6))
        top_sw = sw_df.head(10) if len(sw_df) > 10 else sw_df
        plt.bar(top_sw['Software'], top_sw['Frecuencia'], color='skyblue')
        plt.xlabel('Software')
        plt.ylabel('Frecuencia')
        plt.title('Software más utilizado')
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, "software_comun.png"))
        plt.close()
    
    # Gráfico de tipos de datos
    if not dt_df.empty:
        plt.figure(figsize=(10, 6))
        plt.bar(dt_df['Tipo de Datos'], dt_df['Frecuencia'], color='lightgreen')
        plt.xlabel('Tipo de Datos')
        plt.ylabel('Frecuencia')
        plt.title('Tipos de Datos utilizados')
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, "tipos_datos.png"))
        plt.close()
    
    print("✅ Gráficos de características comunes generados correctamente.")