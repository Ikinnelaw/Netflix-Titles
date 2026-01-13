import pandas as pd 
import logging

logger = logging.getLogger(__name__)

def transform_data(dataframe : pd.DataFrame):

    """Limpieza y transformación de datos """

    print("="*60)
    print("TRANSFORMANDO DATOS")
    print("="*60)

    #Limpieza

    dataframe_clean = dataframe.copy()

    #convertir fechas

    #dataframe_clean['data_added'] = pd.to_datetime(dataframe_clean['date_added'], errors='coerce')

    dataframe_clean['date_added'] = (
        dataframe_clean['date_added']
            .astype(str)  # Convertir a string primero (si hay valores con espacios extra o formato inconsistente)
            .str.strip()  # Eliminar espacios en blanco al inicio o al final
            .pipe(pd.to_datetime, errors='coerce')  # Convertir a datetime, las fechas incorrectas serán NaT
    )

    # Obtener el valor más repetido (la moda) de la columna 'date_added'
    most_frequent_date = dataframe_clean['date_added'].mode()[0]

    # Reemplazar NaT con el valor más repetido
    dataframe_clean['date_added'] = dataframe_clean['date_added'].fillna(most_frequent_date)

    #Rellenar Nulos

    dataframe_clean['director'] = dataframe_clean['director'].fillna('No Director')
    dataframe_clean['cast'] = dataframe_clean['cast'].fillna('No cast')
    dataframe_clean['country'] = dataframe_clean['country'].fillna('Unknow')
    dataframe_clean['rating'] = dataframe_clean['rating'].fillna('Not Rated')

    moda_duration = dataframe_clean['duration'].mode()[0]  # Obtenemos la moda de la columna y lo rellenamos con el valor mas repetido
    dataframe_clean['duration'] = dataframe_clean['duration'].fillna(moda_duration)


    logger.info(f" Datos transformados: {len(dataframe_clean):,} registros")
    logger.info(f" Registros eliminados: {len(dataframe) - len(dataframe_clean):,}\n")

    return dataframe_clean

    

