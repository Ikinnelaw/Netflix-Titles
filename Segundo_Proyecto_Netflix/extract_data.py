import pandas as pd
from pathlib import Path
import os
import logging


# Crear el logger para este modulo
logger = logging.getLogger(__name__) 

BASE_PATH = 'Segundo_Proyecto_Netflix'
DATASET_PATH = f'{BASE_PATH}/Dataset-Netflix/netflix_titles.csv'

def extraer_data():

    logger.info("Iniciando extracciOn de datos")  

    dataframe = pd.read_csv(DATASET_PATH)
    columnas = dataframe.shape[0]
    filas = dataframe.shape[1]

    for i, col in enumerate(dataframe.columns, 1):
        print(f"  {i}. {col}")

    logger.info(f"  Dataset cargado: {columnas} filas x {filas} columnas\n")

    # Tipos de datos
    #print("\nTIPOS DE DATOS:")
    logger.info(dataframe.dtypes)
    
    # Información general
    #print("\nINFORMACIÓN GENERAL:")
    logger.info(dataframe.info())
    
    # Descripción estadística
    #print("\nESTADÍSTICAS DESCRIPTIVAS:")
    logger.info(dataframe.describe())


    return dataframe

extraer_data()