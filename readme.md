
# First Project Netflix DataSet

Este es un proyecto para el análisis de datos de un dataset de Netflix, limpiarlo y analizarlo desde diversas perspectivas (temporal, geográfica, de contenido). Los resultados son organizados en reportes CSV, lo que facilita la interpretación y el uso de la información obtenida.
El dataset es de Kaggle de la siguiente url :

https://www.kaggle.com/datasets/shivamb/netflix-shows




## Objetivos

**Exploración inicial del dataset** : Se realiza un análisis preliminar de los datos, visualizando  las primeras y últimas filas, identificando posibles valores nulos y revisando la estructura general del dataset.

**Limpieza de datos**: Se gestionan valores faltantes y duplicados para garantizar la calidad del dataset antes de realizar el análisis.

**Normalización de fechas**: Se convierte la columna de fechas de adición a Netflix en un formato consistente y se extraen nuevos valores derivados, como el año de los títulos.

**Análisis temporal**: Se analiza la cantidad de títulos añadidos por año, permitiendo identificar las tendencias en la adición de contenido a lo largo del tiempo.

**Análisis geográfico**: Se realiza un análisis sobre los países con más títulos disponibles en la plataforma, proporcionando una visión de la distribución geográfica del contenido.

**Análisis de contenido**: Se examinan los géneros y ratings más comunes, lo que permite identificar las categorías más populares dentro del catálogo de Netflix.

**Generación de insights**: A partir de los datos, se extraen conclusiones clave como el año con más contenido añadido, los géneros más populares y el país con la mayor cantidad de títulos.

**Generación de reportes**: El proyecto produce un conjunto de archivos CSV con los resultados de cada análisis, lo que facilita el acceso y la visualización de los datos procesados. Además, se ofrece un resumen ejecutivo con las métricas clave del dataset.


## Estructura del Proyecto

### Ejecutar Pipeline
``` bash
python -m venv venv

ejecutar Project_Netflix_Clean.py

```

```text
/Primer_Proyecto_Netflix
│
├── /Dataset-Netflix                # Carpeta que contiene el dataset de Netflix
│   └── netflix_titles.csv           # Archivo CSV con los datos de Netflix
│
├── /Reportes_Finales
│   ├── resumen_ejecutivo.csv       # CSV con el resumen ejecutivo del análisis
│   ├── analisis_temporal.csv       # CSV con el análisis temporal por año
│   ├── analisis_geografico.csv     # CSV con el análisis geográfico por país
│   ├── analisis_contenido.csv      # CSV con el análisis de géneros y ratings
│   └── insights.csv                # CSV con los insights interesantes
│
└── Project_Netflix_clean.py             # Script principal para el análisis

```

# Second Project Netflix DataSet

Este es un segundo proyecto usando el mismo dataset de Netflix, extraer limpiarlo y cargarlo a una base de datos 
El dataset es de Kaggle de la siguiente url :

https://www.kaggle.com/datasets/shivamb/netflix-shows

## Objetivos

**Exploración inicial del dataset** : Se extrae la información del dataset y se hace una analisis para encontrar sus valores
y saber las columnas que tiene.

**Limpieza de datos**: Se gestionan valores faltantes y duplicados para garantizar la calidad del dataset antes de cargar el dataset .

**Normalización de fechas**: Se convierte la columna de fechas de adición a Netflix en un formato consistente y se extraen nuevos valores derivados, como el año de los títulos.

**Creación de la Base de Datos**: Se carga toda la data a una base de datos ya sea MySQL o PostgreSQL para realizar analisis directamente desde la base.

**Creación de las Tablas**: Se crean 3 tablas , Contenido , Genero y Países.

**Logs**: Se crea un carpeta de logs para garantizar y visualizar que toda la información fue cargada correctamente.



###     Instalar dependencias Ejecutar Pipeline
``` bash
python -m venv venv
pip install pandas 
pip install mysql-connector-python
pip install psycopg2
ejecutar main.py

```

```text
/Segundo_Proyecto_Netflix
│
├── /Dataset-Netflix                # Carpeta que contiene el dataset de Netflix
│   └── netflix_titles.csv           # Archivo CSV con los datos de Netflix
│
|──/Logs
|    └── etl_netflix.log            #Archivo que crea los logs del registro del csv a la DB (MySQL o PostgreSQL)
├── extract_data.py             # Arhcivo para extraer la data del CSV
│── load_data_MySQL.py          # Archivo para Crear la conexión a DB ,  crear tablas y hacer registros
│── transform_Data.py           #Archivo para limpiar toda la data y sea consistente para cargar en la DB
└── mainn.py                    # Script principal ejecutar el Pipeline
```