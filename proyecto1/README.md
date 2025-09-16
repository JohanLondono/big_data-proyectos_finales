# Análisis Bibliográfico de Artículos Científicos

Este proyecto proporciona herramientas para procesar y analizar archivos bibliográficos en formato BIB, generando estadísticas y visualizaciones sobre países de autores, años de publicación y características comunes de los artículos.

## Funcionalidades

El sistema puede:

1. **Procesar archivos BIB**: Convertir archivos BIB a CSV eliminando duplicados.
2. **Análisis por países**: Generar una tabla Excel con la distribución de artículos por países de los autores.
3. **Análisis por años**: Generar una tabla Excel con la distribución de artículos por años de publicación.
4. **Análisis de características**: Identificar características comunes como:
   - Software utilizado
   - Algoritmos mencionados
   - Tipos de datos analizados
   - Tamaño de los datasets utilizados

## Metodología de Análisis

### Procesamiento de Archivos BIB

El procesamiento de archivos BIB se realiza mediante las siguientes etapas:

1. **Lectura de archivos**: Utilizamos la biblioteca `bibtexparser` para leer los archivos BIB y convertirlos en estructuras de datos manipulables.

2. **Normalización**: Transformamos las entradas bibliográficas a un formato consistente:
   - Aseguramos que todos los campos tengan el mismo nombre (por ejemplo, 'journal' y 'booktitle' se unifican)
   - Normalizamos tipos de publicaciones
   - Manejamos campos faltantes con valores por defecto

3. **Deduplicación**: Eliminamos entradas duplicadas basándonos en el título de los artículos:
   - Normalizamos los títulos (minúsculas, sin espacios extras)
   - Identificamos duplicados utilizando `pandas.DataFrame.duplicated()`
   - Conservamos la primera ocurrencia de cada artículo

4. **Exportación**: Guardamos los datos procesados en formato CSV para facilitar análisis posteriores.

### Análisis de Distribución por Países

El análisis de países se realiza siguiendo estos pasos:

1. **Extracción de países**: Analizamos el campo 'author' de cada entrada para identificar países:
   - Buscamos nombres de países conocidos dentro del texto de los autores
   - Normalizamos nombres de países (por ejemplo, "USA" y "United States" se unifican)
   - Cuando no se puede determinar el país, utilizamos "No especificado"

2. **Conteo y análisis**:
   - Utilizamos `collections.Counter` para contar la frecuencia de cada país
   - Calculamos porcentajes sobre el total de artículos
   - Ordenamos por frecuencia para identificar los países más representados

3. **Visualización**:
   - Generamos una tabla Excel con países, conteos y porcentajes
   - Creamos un gráfico de barras destacando los países más frecuentes
   - Para mejorar la legibilidad, limitamos el gráfico a los 10 países más frecuentes

El código identifica países mediante una lista predefinida de nombres de países comunes y busca estas cadenas en la información de los autores. Esta es una aproximación simplificada; en un análisis más sofisticado se utilizarían técnicas de procesamiento de lenguaje natural (NLP) para extraer afiliaciones institucionales y luego mapearlas a países.

### Análisis de Distribución por Años

El análisis temporal de publicaciones se realiza con el siguiente proceso:

1. **Extracción de años**: 
   - Obtenemos el año de publicación de cada artículo desde el campo 'year'
   - Convertimos a formato numérico y eliminamos valores no válidos
   - Aseguramos que todos los años sean enteros para análisis consistente

2. **Análisis estadístico**:
   - Utilizamos `pandas.Series.value_counts()` para contar la frecuencia de cada año
   - Calculamos el porcentaje que representa cada año sobre el total de publicaciones
   - Ordenamos cronológicamente para observar tendencias temporales

3. **Visualización**:
   - Creamos una tabla Excel con años, conteos y porcentajes
   - Generamos un gráfico de barras que muestra la evolución temporal de publicaciones
   - Añadimos una cuadrícula para facilitar la lectura de los valores

Este análisis permite identificar tendencias en la actividad de investigación, períodos de mayor producción científica, y posibles ciclos o patrones temporales en el área de estudio.

### Análisis de Características Comunes

Este análisis identifica patrones y elementos compartidos entre los artículos:

1. **Extracción de características**: Analizamos principalmente los abstracts para identificar:
   
   - **Algoritmos utilizados**:
     - Buscamos menciones de algoritmos comunes (Machine Learning, Deep Learning, K-means, etc.)
     - Utilizamos una lista predefinida de algoritmos relevantes en el campo
     - Comparamos contra el texto normalizado (en minúsculas) para mayor precisión
   
   - **Software mencionado**:
     - Identificamos herramientas y tecnologías (Python, R, TensorFlow, etc.)
     - La detección se basa en una lista amplia de software relevante en investigación
     - Registramos todas las menciones para análisis de frecuencia
   
   - **Tipos de datos**:
     - Detectamos menciones a formatos de datos (imágenes, texto, audio, etc.)
     - Identificamos estructuras de datos (tabular, grafos, series temporales, etc.)
     - Capturamos menciones sobre fuentes de datos (bases de datos, sensores, etc.)
   
   - **Tamaños de datasets**:
     - Utilizamos expresiones regulares para detectar menciones de tamaño de datos
     - Buscamos patrones como "X samples", "Y records", unidades de almacenamiento (GB, TB)
     - Capturamos descripciones cualitativas (large dataset, small sample, etc.)

2. **Análisis de frecuencia**:
   - Para cada categoría, contamos y clasificamos las menciones
   - Identificamos elementos predominantes en cada dimensión
   - Utilizamos `collections.Counter` para organizar los resultados

3. **Generación de resultados**:
   - Creamos un archivo Excel con múltiples hojas (una por categoría)
   - Generamos gráficos individuales para visualizar las características más comunes
   - Ordenamos por frecuencia para destacar los elementos predominantes

Este análisis multidimensional revela las tendencias metodológicas, tecnológicas y de datos en el conjunto de artículos, proporcionando una visión integral de la investigación en el área.

## Estructura del Proyecto

```
proyecto2/
├── data/
│   ├── raw/           # Archivos BIB originales
│   └── processed/     # Archivos CSV procesados
├── results/           # Tablas Excel y gráficas generadas
├── src/
│   ├── processing/    # Módulos para procesamiento de datos
│   │   ├── data_reader.py  # Lectura y normalización de archivos BIB
│   │   └── data_cleaner.py # Limpieza y deduplicación de datos
│   └── analysis/      # Módulos para análisis específicos
│       ├── country_analysis.py  # Análisis por países
│       ├── year_analysis.py     # Análisis por años 
│       └── common_features.py   # Análisis de características comunes
└── main.py           # Script principal
```

## Detalles de Implementación

### Módulo de Procesamiento (`src/processing/`)

1. **data_reader.py**: 
   - Función `parse_bib_file()`: Lee archivos BIB y maneja diferentes codificaciones
   - Función `normalize_bib_entry()`: Asegura formato consistente para entradas bibliográficas
   - Función `load_and_normalize_bib_files()`: Procesa directorio completo de archivos BIB

2. **data_cleaner.py**:
   - Función `unify_and_deduplicate()`: Elimina duplicados y normaliza datos
   - Maneja valores nulos y guarda tanto entradas únicas como duplicados

### Módulos de Análisis (`src/analysis/`)

1. **country_analysis.py**:
   - Función `extract_author_countries()`: Identifica países en texto de autores
   - Función `analyze_countries()`: Genera análisis estadístico y visualizaciones

2. **year_analysis.py**:
   - Función `analyze_years()`: Procesa, analiza y visualiza distribución temporal

3. **common_features.py**:
   - Funciones de extracción para distintos tipos de características:
     - `extract_algorithms()`: Detecta algoritmos mencionados
     - `extract_software()`: Identifica herramientas y tecnologías
     - `extract_data_types()`: Detecta tipos de datos utilizados
     - `extract_data_size()`: Busca menciones sobre tamaño de datasets
   - Función `analyze_common_features()`: Integra análisis y genera resultados
   - Función `create_feature_charts()`: Crea visualizaciones específicas para cada categoría

### Script Principal (`main.py`)

- Menú interactivo con opciones para cada tipo de análisis
- Funciones independientes para cada tipo de procesamiento
- Manejo de argumentos de línea de comandos para automatización
- Control de errores y feedback claro al usuario

## Requisitos

- Python 3.6+
- pandas: Para procesamiento y análisis de datos
- bibtexparser: Para lectura de archivos BIB
- matplotlib: Para generación de visualizaciones
- nltk: Para procesamiento de texto y análisis lingüístico
- openpyxl: Para generación de archivos Excel

Instalar dependencias:

```bash
pip install -r requirements.txt
```

## Uso

### Interfaz Gráfica

Ejecute el script principal y siga las opciones del menú:

```bash
python main.py
```

### Línea de Comandos

También puede ejecutar funciones específicas mediante argumentos:

```bash
# Procesar archivos BIB a CSV
python main.py --mode process

# Análisis por países
python main.py --mode countries

# Análisis por años
python main.py --mode years

# Análisis de características comunes
python main.py --mode features

# Ejecutar todos los análisis
python main.py --mode all
```

## Flujo de Trabajo

1. Coloque archivos BIB en la carpeta `data/raw/`
2. Procese los archivos para generar CSV
3. Ejecute los análisis deseados
4. Revise resultados en la carpeta `results/`

## Resultados Generados

### Tablas Excel

El sistema genera los siguientes archivos Excel:

1. **distribucion_paises.xlsx**:
   - **Estructura**: Contiene columnas para País, Cantidad de Artículos y Porcentaje (%)
   - **Contenido**: Lista ordenada de países identificados en los artículos
   - **Análisis**: Permite identificar países líderes en investigación sobre el tema

2. **distribucion_anios.xlsx**:
   - **Estructura**: Contiene columnas para Año, Cantidad de Artículos y Porcentaje (%)
   - **Contenido**: Lista cronológica de años con publicaciones
   - **Análisis**: Facilita la identificación de tendencias temporales y evolución del campo

3. **caracteristicas_comunes.xlsx** (múltiples hojas):
   - **Hoja "Algoritmos"**: Lista de algoritmos mencionados y su frecuencia
   - **Hoja "Software"**: Herramientas y tecnologías identificadas y su prevalencia
   - **Hoja "Tipos de Datos"**: Categorías de datos utilizados en los estudios
   - **Hoja "Tamaños de Datos"**: Menciones sobre dimensiones de datasets utilizados

### Visualizaciones

El sistema también genera las siguientes visualizaciones en formato PNG:

1. **distribucion_paises.png**:
   - Gráfico de barras que muestra los países más representados
   - Limitado a los 10 países más frecuentes para mejor legibilidad
   - Colores distintivos para facilitar la interpretación visual

2. **distribucion_anios.png**:
   - Gráfico de barras cronológico que muestra la evolución temporal
   - Incluye cuadrícula para facilitar la lectura de valores
   - Permite identificar años de mayor producción científica

3. **algoritmos_comunes.png**:
   - Visualización de los algoritmos más mencionados
   - Ordenados por frecuencia decreciente

4. **software_comun.png**:
   - Representación de las herramientas más utilizadas
   - Destacando tecnologías predominantes en el campo

5. **tipos_datos.png**:
   - Visualización de los tipos de datos más frecuentes
   - Permite identificar formatos y estructuras de datos prevalentes

Estos resultados proporcionan una visión integral sobre la distribución geográfica, temporal y metodológica de la investigación en el área analizada, facilitando la identificación de tendencias, colaboraciones internacionales y evolución de métodos y herramientas a lo largo del tiempo.