"""
Módulo para leer y normalizar archivos bibliográficos en formato BIB.
"""

import os
import pandas as pd
import bibtexparser
from bibtexparser.bparser import BibTexParser
from bibtexparser.customization import convert_to_unicode

def parse_bib_file(file_path):
    """
    Parsea un archivo BIB y lo convierte en un diccionario de datos.
    
    Args:
        file_path (str): Ruta al archivo BIB
        
    Returns:
        list: Lista de entradas bibliográficas
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as bibtex_file:
            parser = BibTexParser(common_strings=True)
            parser.customization = convert_to_unicode
            bib_database = bibtexparser.load(bibtex_file, parser=parser)
            return bib_database.entries
    except UnicodeDecodeError:
        # Intentar con otra codificación si utf-8 falla
        try:
            with open(file_path, 'r', encoding='latin-1') as bibtex_file:
                parser = BibTexParser(common_strings=True)
                parser.customization = convert_to_unicode
                bib_database = bibtexparser.load(bibtex_file, parser=parser)
                return bib_database.entries
        except Exception as e:
            print(f"Error al parsear el archivo {file_path}: {e}")
            return []
    except Exception as e:
        print(f"Error al parsear el archivo {file_path}: {e}")
        return []

def normalize_bib_entry(entry):
    """
    Normaliza una entrada bibliográfica para asegurar un formato consistente.
    
    Args:
        entry (dict): Entrada bibliográfica
        
    Returns:
        dict: Entrada normalizada
    """
    # Asegurar que los campos comunes existan
    required_fields = ['title', 'author', 'year', 'journal', 'abstract', 'keywords', 'doi']
    
    normalized_entry = {}
    
    for field in required_fields:
        # Convertir a minúsculas para una búsqueda no sensible a mayúsculas
        field_lower = field.lower()
        
        # Buscar el campo en la entrada original
        value = None
        
        # Búsqueda exacta
        if field_lower in entry:
            value = entry[field_lower]
        
        # Búsqueda por campo alternativo
        elif field_lower == 'journal' and 'booktitle' in entry:
            value = entry['booktitle']
        elif field_lower == 'keywords' and 'keyword' in entry:
            value = entry['keyword']
        
        normalized_entry[field_lower] = value if value else ""
    
    # Añadir campo para tipo de publicación
    normalized_entry['type'] = entry.get('ENTRYTYPE', '').lower()
    
    return normalized_entry

def load_and_normalize_bib_files(directory):
    """
    Carga y normaliza todos los archivos BIB en un directorio.
    
    Args:
        directory (str): Ruta al directorio con archivos BIB
        
    Returns:
        pd.DataFrame: DataFrame con todas las entradas bibliográficas
    """
    all_entries = []
    
    bib_files = [f for f in os.listdir(directory) if f.endswith('.bib')]
    
    for bib_file in bib_files:
        file_path = os.path.join(directory, bib_file)
        print(f"Procesando archivo: {bib_file}")
        
        # Parsear el archivo BIB
        entries = parse_bib_file(file_path)
        
        # Normalizar cada entrada
        normalized_entries = [normalize_bib_entry(entry) for entry in entries]
        
        # Agregar a la lista de todas las entradas
        all_entries.extend(normalized_entries)
    
    # Crear DataFrame
    if all_entries:
        df = pd.DataFrame(all_entries)
        print(f"Total de entradas bibliográficas cargadas: {len(df)}")
        return df
    else:
        print("No se encontraron entradas bibliográficas válidas.")
        return pd.DataFrame()