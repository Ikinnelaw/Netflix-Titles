import pandas as pd
from pathlib import Path
import os

# ============================================
# CONFIGURACIÓN (cambia solo esta parte)
# ============================================
BASE_PATH = 'Primer_Proyecto_Netflix'
DATASET_PATH = f'{BASE_PATH}/Dataset-Netflix/netflix_titles.csv'
REPORTES_PATH = f'{BASE_PATH}/Reportes_Finales'

# Crear carpeta de reportes si no existe
os.makedirs(REPORTES_PATH, exist_ok=True)

# ============================================
# FUNCIONES (cada una recibe y retorna el DataFrame)
# ============================================

def cargar_dataset(ruta):
    """Carga el CSV y retorna el DataFrame"""
    print("=" * 60)
    print("CARGANDO DATASET...")
    print("=" * 60)
    
    df = pd.read_csv(ruta)
    columnas = df.shape[0]
    filas = df.shape[1]
    print(f"  Dataset cargado: {columnas} filas x {filas} columnas\n")
    
    return df  # Retorna el DataFrame para usarlo después


def explorar_datos(df):
    """Explora el dataset - Exploramos la información general del dataser"""
    print("=" * 60)
    print("EJERCICIO 1: EXPLORACIÓN DE DATOS")
    print("=" * 60)
    
    # Primeras 10 filas
    print("\nPRIMERAS 10 FILAS:")
    print(df.head(10))
    
    # Últimas 10 filas
    print("\nÚLTIMAS 10 FILAS:")
    print(df.tail(10))
    
    # Dimensiones del dataset
    print(f"\nDIMENSIONES:")
    print(f"  Filas: {df.shape[0]:,}")
    print(f"  Columnas: {df.shape[1]}")
    
    # Nombres de columnas
    print(f"\nCOLUMNAS ({len(df.columns)}):")
    for i, col in enumerate(df.columns, 1):
        print(f"  {i}. {col}")
    
    # Tipos de datos
    print("\nTIPOS DE DATOS:")
    print(df.dtypes)
    
    # Información general
    print("\nINFORMACIÓN GENERAL:")
    df.info()
    
    # Valores nulos
    print("\nVALORES NULOS POR COLUMNA:")
    print(df.isnull().sum())
    
    # Descripción estadística
    print("\nESTADÍSTICAS DESCRIPTIVAS:")
    print(df.describe())
    
    return df  # Retorna el mismo DataFrame (sin cambios)


def limpiar_datos(df):
    """Limpia el dataset - RECIBE df, RETORNA df limpio"""
    print("\n" + "=" * 60)
    print("EJERCICIO 2: LIMPIEZA DE DATOS")
    print("=" * 60)
    
    # Conteo antes
    nulos_antes = df.isnull().sum().sum()
    filas_antes = len(df)
    
    # Eliminar nulos
    df = df.dropna()
    
    # Eliminar duplicados
    df = df.drop_duplicates()
    
    # Conteo después
    nulos_despues = df.isnull().sum().sum()
    filas_despues = len(df)
    
    print(f"Valores nulos eliminados: {nulos_antes}")
    print(f"Filas eliminadas: {filas_antes - filas_despues:,}")
    print(f"Filas restantes: {filas_despues:,}")
    
    # Guardar dataset limpio
    output_path = f'{BASE_PATH}/Netflix_dataset_clean.csv'
    df.to_csv(output_path, index=False)
    print(f"\n  Archivo guardado: {output_path}")
    
    return df  # Retorna el DataFrame LIMPIO


def normalizar_columnas(df):
    """Normaliza fechas y crea columnas derivadas"""
    print("\n" + "=" * 60)
    print("EJERCICIO 3: NORMALIZACIÓN")
    print("=" * 60)
    
    # Normalizar fechas
    df['date_added'] = pd.to_datetime(
        df['date_added'].astype(str).str.strip(),
        errors='coerce'
    )
    
    # Crear columna year_added
    df['year_added'] = df['date_added'].dt.year
    
    # Verificar
    nat_count = df['date_added'].isnull().sum()
    if nat_count > 0:
        print(f"⚠ Advertencia: {nat_count} fechas inválidas (NaT)")
    
    print(f" Columna 'year_added' creada")
    print(f"  Rango de años: {df['year_added'].min():.0f} - {df['year_added'].max():.0f}")
    
    return df  # Retorna el DataFrame con nuevas columnas


def estadisticas_basicas(df):
    """Calcula estadísticas descriptivas"""
    print("\n" + "=" * 60)
    print("EJERCICIO 4: ESTADÍSTICAS BÁSICAS")
    print("=" * 60)
    
    # Distribución de contenido
    print("\nDISTRIBUCIÓN DE CONTENIDO:")
    conteo_tipo = df['type'].value_counts()
    for tipo, cantidad in conteo_tipo.items():
        porcentaje = (cantidad / len(df)) * 100
        print(f"  {tipo}: {cantidad:,} ({porcentaje:.1f}%)")
    
    # Top 5 países
    print("\nTOP 5 PAÍSES CON MÁS CONTENIDO:")
    top_paises = df['country'].value_counts().head(5)
    for pais, cantidad in top_paises.items():
        print(f"  {pais}: {cantidad:,}")
    
    # Contenido agregado en 2020
    print("\nCONTENIDO AGREGADO EN 2020:")
    contenido_2020 = len(df[df['year_added'] == 2020])
    print(f"  Total: {contenido_2020:,} títulos")
    
    # Rating más común
    print("\nRATING MÁS COMÚN:")
    valor_comun = df['rating'].mode()[0]
    frecuencia = df['rating'].value_counts()[valor_comun]
    print(f"  {valor_comun}: {frecuencia:,} títulos")
    
    return df  # Retorna el mismo DataFrame


def transformar_datos(df):
    """Crea transformaciones y filtros avanzados"""
    print("\n" + "=" * 60)
    print("EJERCICIO 5: TRANSFORMACIONES")
    print("=" * 60)
    
    # Contenido posterior a 2018
    df['is_after_2018'] = df['year_added'] > 2018
    print(f"Columna 'is_after_2018' creada")
    
    # Extraer duración numérica
    df['duration_numeric'] = df['duration'].str.extract('(\d+)').astype(int)
    print(f"  Columna 'duration_numeric' creada")
    
    # Clasificación por año
    years = [0, 2010, 2017, 2025]
    labels = ['Viejo', 'Medio', 'Nuevo']
    df['clasificacion'] = pd.cut(df['year_added'], bins=years, labels=labels, right=False)
    print(f"  Columna 'clasificacion' creada")
    
    # Guardar con nuevas columnas
    output_path = f'{BASE_PATH}/Netflix_dataset_newColumns.csv'
    df.to_csv(output_path, index=False)
    print(f"\n  Dataset con nuevas columnas guardado")
    
    # Filtros avanzados
    print("\nFILTROS AVANZADOS:")
    
    # Películas USA
    movies_usa = df[df['country'].str.upper() == 'UNITED STATES']
    print(f"  Contenido de USA: {len(movies_usa):,}")
    movies_usa.to_csv(f'{BASE_PATH}/Netflix_movies_usa.csv', index=False)
    
    # Contenido 2020 TV-MA
    movies_2020_tvma = df[
        (df['year_added'] == 2020) & 
        (df['rating'].str.contains('TV-MA', case=False, na=False))
    ]
    print(f"  Contenido 2020 + TV-MA: {len(movies_2020_tvma):,}")
    movies_2020_tvma.to_csv(f'{BASE_PATH}/Netflix_movies_year_2020_tvma.csv', index=False)
    
    # Películas >100 minutos
    movies_over_100 = df[df['duration_numeric'] > 100]
    print(f"  Películas >100 min: {len(movies_over_100):,}")
    movies_over_100.to_csv(f'{BASE_PATH}/Netflix_movies_over_100m.csv', index=False)
    
    return df  # Retorna el DataFrame transformado


def analisis_avanzado(df):
    """Análisis de agrupaciones y rankings"""
    print("\n" + "=" * 60)
    print("EJERCICIO 6: ANÁLISIS AVANZADO")
    print("=" * 60)
    
    # Contenido por año
    print("\nCONTENIDO AGREGADO POR AÑO:")
    content_by_year = df.groupby('year_added').size().sort_index()
    print(content_by_year.tail(10))  # Últimos 10 años
    
    # Películas vs Series por año
    print("\nPELÍCULAS VS SERIES POR AÑO:")
    content_by_type = df.groupby(['year_added', 'type']).size().unstack(fill_value=0)
    print(content_by_type.tail(5))
    
    # Año con más contenido
    year_most = df['year_added'].value_counts().idxmax()
    count_most = df['year_added'].value_counts().max()
    print(f"\nAño con más contenido: {year_most:.0f} ({count_most:,} títulos)")
    
    # Top 10 directores
    print("\nTOP 10 DIRECTORES:")
    top_directors = df['director'].value_counts().head(10)
    for i, (director, count) in enumerate(top_directors.items(), 1):
        print(f"  {i}. {director}: {count} títulos")
    
    # Top 10 países
    print("\nTOP 10 PAÍSES:")
    top_countries = df['country'].value_counts().head(10)
    for i, (country, count) in enumerate(top_countries.items(), 1):
        print(f"  {i}. {country}: {count:,} títulos")
    
    # Top 5 géneros
    print("\nTOP 5 GÉNEROS:")
    top_genres = df['listed_in'].value_counts().head(5)
    for i, (genre, count) in enumerate(top_genres.items(), 1):
        print(f"  {i}. {genre}: {count} títulos")
    
    return df  # Retorna el DataFrame


def generar_reporte(df):
    """
    Genera un reporte completo con:
    - Resumen ejecutivo
    - Análisis temporal
    - Análisis geográfico
    - Análisis de contenido
    - Insights interesantes
    """
    
    # Resumen Ejecutivo
    print("\n" + "=" * 60)
    print("RESUMEN EJECUTIVO")
    print("=" * 60)
    resumen = {
        'Total de Títulos': len(df),
        'Año más reciente añadido': df['year_added'].max(),
        'Año más antiguo añadido': df['year_added'].min(),
        'Rating más común': df['rating'].mode()[0],
        'País con más títulos': df['country'].value_counts().idxmax(),
        'Género más común': df['listed_in'].value_counts().idxmax()
    }
    
    for key, value in resumen.items():
        print(f"{key}: {value}")
    
    # Análisis Temporal
    print("\n" + "=" * 60)
    print("ANÁLISIS TEMPORAL POR AÑO")
    print("=" * 60)
    temporal = df.groupby('year_added').size().reset_index(name='Total de títulos')
    print(temporal)

    # Análisis Geográfico (por País)
    print("\n" + "=" * 60)
    print("ANÁLISIS GEOGRÁFICO POR PAÍS")
    print("=" * 60)
    geografico = df['country'].value_counts().reset_index(name='Total de títulos')
    geografico.columns = ['País', 'Total de títulos']
    print(geografico.head(10))  # Mostrar los primeros 10 países

    # Análisis de Contenido (Géneros, Ratings)
    print("\n" + "=" * 60)
    print("ANÁLISIS DE CONTENIDO")
    print("=" * 60)
    contenido = {
        'Distribución de Géneros': df['listed_in'].value_counts().head(5),
        'Distribución de Ratings': df['rating'].value_counts().head(5)
    }
    
    for key, value in contenido.items():
        print(f"\n{key}:")
        print(value)
    
    # Insights interesantes
    print("\n" + "=" * 60)
    print("INSIGHTS INTERESANTES")
    print("=" * 60)
    insights = {
        'Año con más contenido': df['year_added'].value_counts().idxmax(),
        'País con más contenido': df['country'].value_counts().idxmax(),
        'Rating más común': df['rating'].mode()[0],
        'Género más común': df['listed_in'].value_counts().idxmax(),
        'Películas más largas (duración > 100 mins)': len(df[df['duration_numeric'] > 100]),
    }
    
    for key, value in insights.items():
        print(f"{key}: {value}")

    # Guardar en múltiples CSVs
    print("\n Guardando resultados en CSVs...")
    
    # Resumen Ejecutivo
    resumen_df = pd.DataFrame([resumen])
    resumen_df.to_csv(f"{REPORTES_PATH}/resumen_ejecutivo.csv", index=False)
    
    # Análisis Temporal
    temporal.to_csv(f"{REPORTES_PATH}/analisis_temporal.csv", index=False)
    
    # Análisis Geográfico
    geografico.to_csv(f"{REPORTES_PATH}/analisis_geografico.csv", index=False)
    
    # Análisis de Contenido (Géneros y Ratings)
    for key, value in contenido.items():
        value.to_csv(f"{REPORTES_PATH}/{key.lower().replace(' ', '_')}.csv", index=False)
    
    # Insights
    insights_df = pd.DataFrame([insights])
    insights_df.to_csv(f"{REPORTES_PATH}/insights.csv", index=False)
    
    print(" Reporte generado y guardado con éxito.")

# ============================================
# FUNCIÓN PRINCIPAL - coordina todo
# ============================================

def main():
    """
    Ejecuta todo el análisis en orden.
    La clave: carga el CSV UNA VEZ y lo pasa entre funciones.
    """
   
    print("ANÁLISIS COMPLETO DEL DATASET DE NETFLIX")

    
    # 1. Cargar datos UNA SOLA VEZ
    df = cargar_dataset(DATASET_PATH)
    
    # 2. Pasar el DataFrame entre funciones
    df = explorar_datos(df)
    df = limpiar_datos(df)
    df = normalizar_columnas(df)
    df = estadisticas_basicas(df)
    df = transformar_datos(df)
    df = analisis_avanzado(df)

    # 3. Generar el reporte completo
    generar_reporte(df)
    
    print("\n" + "=" * 60)
    print(" ANÁLISIS COMPLETADO")
    print("=" * 60)
    
    return df  # Retorna el DataFrame final por si lo necesitas


# ============================================
# EJECUTAR EL PROGRAMA
# ============================================

if __name__ == "__main__":
    # Opción 1: Ejecutar todo
    df_final = main()
    
    # Opción 2: Ejecutar funciones individuales
    # df = cargar_dataset(DATASET_PATH)
    # df = limpiar_datos(df)
    # df = estadisticas_basicas(df)
    # etc...