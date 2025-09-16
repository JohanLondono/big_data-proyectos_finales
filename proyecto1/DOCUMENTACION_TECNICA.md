# Documentación Técnica del Proyecto

Este documento proporciona una descripción detallada del funcionamiento interno del sistema de análisis bibliográfico, explicando los algoritmos implementados, las decisiones de diseño y los detalles técnicos de cada componente.

## 1. Arquitectura General

El proyecto sigue una arquitectura modular con separación clara de responsabilidades:

- **Capa de entrada/salida**: Manejo de archivos BIB, CSV, Excel y visualizaciones
- **Capa de procesamiento**: Transformación y normalización de datos bibliográficos
- **Capa de análisis**: Algoritmos específicos para cada tipo de análisis
- **Capa de presentación**: Generación de tablas y visualizaciones de resultados

## 2. Procesamiento de Datos Bibliográficos

### 2.1. Lectura de Archivos BIB

La función `parse_bib_file()` en `data_reader.py` implementa el siguiente algoritmo:

1. Intenta leer el archivo con codificación UTF-8
2. Si falla, reintenta con codificación Latin-1 (común en archivos BIB antiguos)
3. Utiliza `bibtexparser` para interpretar la estructura del archivo
4. Aplica personalización para convertir caracteres a Unicode
5. Devuelve una lista de entradas bibliográficas como diccionarios

El manejo de múltiples codificaciones es crucial debido a la variabilidad en cómo se generan los archivos BIB desde diferentes sistemas.

### 2.2. Normalización de Entradas

La función `normalize_bib_entry()` asegura la consistencia del formato:

1. Define un conjunto de campos estándar requeridos
2. Para cada campo, busca en la entrada original (considerando variaciones)
3. Maneja casos especiales como 'journal'/'booktitle' o 'keywords'/'keyword'
4. Asigna valores por defecto para campos faltantes
5. Normaliza el tipo de publicación

Esta normalización es esencial para permitir un análisis consistente posteriormente.

### 2.3. Deduplicación

El proceso de deduplicación en `data_cleaner.py` sigue este enfoque:

1. Rellena valores nulos con cadenas vacías para evitar errores
2. Normaliza la columna de deduplicación (generalmente 'title'):
   - Convierte a minúsculas
   - Elimina espacios extras
3. Identifica duplicados usando `pandas.DataFrame.duplicated()`
4. Conserva la primera ocurrencia y registra las duplicadas
5. Genera estadísticas sobre registros únicos y duplicados

## 3. Análisis de Países

### 3.1. Extracción de Países

La función `extract_author_countries()` implementa una técnica simplificada de extracción:

1. Define una lista de nombres de países comunes
2. Busca cada nombre en el texto de autor (insensible a mayúsculas/minúsculas)
3. Normaliza variaciones de nombres (por ejemplo, "USA" → "United States")
4. Si no encuentra país, asigna "No especificado"

En un sistema de producción más avanzado, este proceso podría mejorarse con:
- Análisis de afiliaciones institucionales
- Geo-codificación basada en nombres de universidades
- Modelos de NLP para extracción de entidades geográficas

### 3.2. Análisis Estadístico de Países

El análisis en `analyze_countries()` procesa los datos de la siguiente manera:

1. Extrae países para cada entrada bibliográfica
2. Utiliza `collections.Counter` para contar frecuencias
3. Construye un DataFrame con países, conteos y porcentajes
4. Ordena por frecuencia descendente
5. Genera visualización limitando a los 10 países más frecuentes para legibilidad

## 4. Análisis de Años

### 4.1. Procesamiento Temporal

La función `analyze_years()` implementa el siguiente algoritmo:

1. Extrae el año de la columna 'year'
2. Convierte a formato numérico usando `pd.to_numeric()`
3. Elimina valores no válidos
4. Asegura que todos los años sean enteros
5. Cuenta frecuencias usando `Series.value_counts()`
6. Calcula porcentajes sobre el total
7. Ordena cronológicamente

### 4.2. Visualización Temporal

La visualización de años se genera con matplotlib:

1. Crea un gráfico de barras con años en eje X y conteos en eje Y
2. Añade etiquetas descriptivas a los ejes
3. Rota etiquetas de eje X para mejor legibilidad
4. Agrega cuadrícula para facilitar lectura de valores
5. Guarda en formato PNG con resolución adecuada

## 5. Análisis de Características Comunes

### 5.1. Detección de Algoritmos

La función `extract_algorithms()` implementa:

1. Define lista de algoritmos comunes en investigación
2. Normaliza el texto del abstract a minúsculas
3. Busca cada algoritmo en el texto normalizado
4. Registra coincidencias en una lista

### 5.2. Detección de Software

Similar a la detección de algoritmos, `extract_software()`:

1. Define lista de herramientas y tecnologías relevantes
2. Normaliza el texto para búsqueda insensible a mayúsculas
3. Busca cada herramienta en el texto
4. Registra coincidencias encontradas

### 5.3. Detección de Tipos de Datos

La función `extract_data_types()` busca menciones de:

1. Formatos de datos (imágenes, texto, audio, etc.)
2. Estructuras de datos (tabular, grafos, redes, etc.)
3. Fuentes de datos (sensores, redes sociales, etc.)

### 5.4. Detección de Tamaño de Datos

La función `extract_data_size()` utiliza expresiones regulares para encontrar:

1. Patrones numéricos seguidos de unidades (GB, MB, muestras, etc.)
2. Descripciones cualitativas (large dataset, small sample)
3. Formatos específicos como "dataset of X participants"

### 5.5. Integración de Resultados

El análisis completo en `analyze_common_features()`:

1. Procesa cada abstract para extraer todas las características
2. Agrega resultados a listas acumulativas
3. Cuenta frecuencias para cada categoría
4. Genera múltiples hojas en un archivo Excel
5. Crea visualizaciones específicas para cada categoría

## 6. Limitaciones y Posibles Mejoras

### 6.1. Limitaciones Actuales

- **Extracción de países**: Basado en búsqueda simple de cadenas, puede generar falsos positivos
- **Análisis de texto**: No considera contexto o semántica
- **Detección de características**: Limitado a listas predefinidas

### 6.2. Mejoras Potenciales

- **NLP avanzado**: Implementar análisis de entidades nombradas para mejor detección
- **Análisis semántico**: Considerar el contexto de las menciones
- **Agrupamiento temático**: Aplicar técnicas de clustering para identificar áreas de investigación
- **Análisis de redes**: Estudiar colaboraciones entre países o instituciones
- **Interfaz gráfica**: Desarrollar UI para facilitar uso por usuarios no técnicos

## 7. Consideraciones de Rendimiento

El sistema está optimizado para conjuntos de datos bibliográficos de tamaño moderado (cientos a miles de entradas). Para datasets muy grandes (decenas de miles), se recomienda:

1. Implementar procesamiento por lotes
2. Optimizar operaciones de memoria
3. Considerar paralelización para el análisis de textos largos

## 8. Guía de Extensibilidad

Para añadir nuevos tipos de análisis:

1. Crear un nuevo módulo en `src/analysis/`
2. Implementar función principal que siga el patrón `analyze_X(input_file, output_dir)`
3. Agregar opción correspondiente en `main.py`
4. Actualizar la documentación