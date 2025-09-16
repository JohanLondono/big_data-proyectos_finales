# Guía de Casos de Uso

Este documento proporciona instrucciones detalladas para escenarios específicos de uso del sistema de análisis bibliográfico.

## Caso 1: Análisis de una Nueva Colección de Artículos

### Paso 1: Preparación de Archivos BIB

1. Obtenga los archivos BIB de las fuentes deseadas (bases de datos académicas, gestores bibliográficos)
2. Coloque los archivos en la carpeta `data/raw/`
3. Asegúrese de que los archivos tengan extensión `.bib`

### Paso 2: Procesamiento de Archivos

1. Ejecute el script principal: `python main.py`
2. Seleccione la opción 1: "Procesar archivos bibliográficos (BIB a CSV)"
3. Espere a que se complete el procesamiento
4. Verifique que se haya creado el archivo `data/processed/unique_entries.csv`

### Paso 3: Análisis Completo

Para realizar todos los análisis de una vez:
1. En el menú principal, seleccione la opción 5: "Ejecutar todos los análisis"
2. Espere a que se completen todos los análisis
3. Revise los resultados en la carpeta `results/`

## Caso 2: Análisis Específico por Países

Si solo desea analizar la distribución por países:

1. Asegúrese de haber procesado los archivos BIB previamente
2. Ejecute el script principal: `python main.py`
3. Seleccione la opción 2: "Análisis de distribución por países"
4. Revise los resultados generados:
   - `results/distribucion_paises.xlsx`: Tabla detallada
   - `results/distribucion_paises.png`: Visualización gráfica

### Interpretación de Resultados por Países

La tabla de países contiene:
- **País**: Nombre del país identificado
- **Cantidad de Artículos**: Número de artículos asociados a ese país
- **Porcentaje (%)**: Proporción sobre el total de artículos

Para análisis más profundos:
- Compare proporciones entre países para identificar líderes en el campo
- Observe la distribución geográfica para detectar clusters regionales
- Identifique países con baja representación para oportunidades de colaboración

## Caso 3: Análisis Temporal por Años

Para analizar la evolución temporal de publicaciones:

1. Asegúrese de haber procesado los archivos BIB previamente
2. Ejecute el script principal: `python main.py`
3. Seleccione la opción 3: "Análisis de distribución por años"
4. Revise los resultados generados:
   - `results/distribucion_anios.xlsx`: Tabla cronológica
   - `results/distribucion_anios.png`: Gráfico de evolución temporal

### Interpretación de Resultados Temporales

La tabla de años permite:
- Identificar años de mayor producción científica
- Detectar tendencias crecientes o decrecientes
- Observar períodos de intensificación de investigación
- Relacionar picos con eventos externos (avances tecnológicos, políticas, etc.)

## Caso 4: Análisis de Características Comunes

Para identificar patrones metodológicos y tecnológicos:

1. Asegúrese de haber procesado los archivos BIB previamente
2. Ejecute el script principal: `python main.py`
3. Seleccione la opción 4: "Análisis de características comunes"
4. Revise los resultados generados:
   - `results/caracteristicas_comunes.xlsx`: Archivo Excel con múltiples hojas
   - Gráficos específicos para cada categoría

### Interpretación de Características Comunes

Este análisis permite:
- **Algoritmos**: Identificar métodos predominantes en el campo
- **Software**: Detectar herramientas más utilizadas
- **Tipos de Datos**: Comprender qué fuentes de información se utilizan
- **Tamaños de Datos**: Evaluar la escala de los experimentos realizados

## Caso 5: Automatización mediante Línea de Comandos

Para integrar este análisis en flujos de trabajo automatizados:

### Procesamiento Completo

```bash
python main.py --mode all
```

### Procesamiento Individual

```bash
# Procesar archivos BIB
python main.py --mode process

# Análisis de países
python main.py --mode countries

# Análisis de años
python main.py --mode years

# Análisis de características
python main.py --mode features
```

## Caso 6: Análisis de Diferentes Colecciones

Para analizar múltiples colecciones de artículos:

1. Cree copias del directorio del proyecto con diferentes nombres
2. En cada copia, coloque los archivos BIB correspondientes en `data/raw/`
3. Ejecute el procesamiento y análisis en cada proyecto independiente
4. Compare los resultados obtenidos entre las diferentes colecciones

## Recomendaciones Generales

- **Calidad de datos**: Verifique que los archivos BIB contengan campos completos
- **Tamaño de muestra**: Para resultados estadísticamente significativos, use al menos 30-40 artículos
- **Complementariedad**: Combine diferentes análisis para obtener una visión integral
- **Análisis comparativo**: Compare resultados entre diferentes períodos o áreas temáticas
- **Visualización**: Utilice los gráficos generados para presentaciones o informes