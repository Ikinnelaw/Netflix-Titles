import mysql.connector
import pandas as pd
import os , logging
from mysql.connector import Error


logger = logging.getLogger(__name__)

def create_db(host, user, password, database):

    try:
        # Crear la conexión
        conexion = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            #database=database
        )
        cursor = conexion.cursor()
    
        # Crear la base de datos si no existe
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {database}")
        logger.info(f"Base de datos '{database}' verificada/creada")

        # 3 Conectarse  la base creada
        conexion.database = database
        conexion.commit()

        # Crear las tablas
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS contenido (
                id INT AUTO_INCREMENT PRIMARY KEY,
                show_id VARCHAR(255) UNIQUE,
                titulo VARCHAR(255) NOT NULL,
                tipo VARCHAR(50) NOT NULL,
                director VARCHAR(255),
                elenco TEXT,
                fecha_agregado DATE,
                año_lanzamiento INT,
                rating VARCHAR(50),
                duracion VARCHAR(50),
                descripcion TEXT,
                fecha_carga TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS paises (
                id INT AUTO_INCREMENT PRIMARY KEY,
                contenido_id INT,
                pais VARCHAR(255) NOT NULL,
                FOREIGN KEY (contenido_id) REFERENCES contenido(id)
            )
        ''')

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS generos (
                id INT AUTO_INCREMENT PRIMARY KEY,
                contenido_id INT,
                genero VARCHAR(255) NOT NULL,
                FOREIGN KEY (contenido_id) REFERENCES contenido(id)
            )
        ''')

        conexion.commit()
        logger.info(f" Base de datos {database} creada.")
        logger.info(f" Tablas creadas: contenido, paises, generos\n")
        
        if conexion.is_connected():
            logger.info("¡Conexion exitosa a la base de datos!")
            return conexion
        else:
            logger.error("No se pudo conectar a la base de datos.")
            return None
    except Error as e:
        logger.error(f"Error al conectar a la base de datos: {e}")
        return None


def cargar_datos(df : pd.DataFrame, conn ):
    """Inserta datos en las tablas"""
    #print("="*60)
    #print(" CARGANDO DATOS A LA BASE")
    #print("="*60)
    
    cursor = conn.cursor()
    registros_insertados = 0
    
    for idx, row in df.iterrows():

        # Verificar si hay valores NaN y mostrarlos
        if row.isnull().any():
            print(f"Fila {idx} contiene NaN: {row}")
        try:
            # 1. Insertar en tabla contenido
            cursor.execute('''
                INSERT IGNORE INTO contenido 
                (show_id, titulo, tipo, director, elenco, fecha_agregado, 
                año_lanzamiento, rating, duracion, descripcion)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            ''', (
                row['show_id'] if pd.notna(row['show_id']) else None,
            row['title'] if pd.notna(row['title']) else None,
            row['type'] if pd.notna(row['type']) else None,
            row['director'] if pd.notna(row['director']) else None,
            row['cast'] if pd.notna(row['cast']) else None,
            row['date_added'] if pd.notna(row['date_added']) else None,
            row['release_year'] if pd.notna(row['release_year']) else None,
            row['rating'] if pd.notna(row['rating']) else None,
            row['duration'] if pd.notna(row['duration']) else None,
            row['description'] if pd.notna(row['description']) else None
        ))
            
            # Obtener el ID del contenido recién insertado
            contenido_id = cursor.lastrowid
            
            # 2. Insertar países (puede ser múltiple)
            if pd.notna(row['country']) and row['country'] != 'Unknown':
                paises = [p.strip() for p in str(row['country']).split(',')]
                for pais in paises:
                    cursor.execute('''
                        INSERT INTO paises (contenido_id, pais)
                        VALUES (%s, %s)
                    ''', (contenido_id, pais))
            
            # 3. Insertar géneros (puede ser múltiple)
            if pd.notna(row['listed_in']):
                generos = [g.strip() for g in str(row['listed_in']).split(',')]
                for genero in generos:
                    cursor.execute('''
                        INSERT INTO generos (contenido_id, genero)
                        VALUES (%s, %s)
                    ''', (contenido_id, genero))
            
            registros_insertados += 1
            
            # Progreso cada 1000 registros
            if registros_insertados % 1000 == 0:
                logger.info(f"  Procesados: {registros_insertados:,} registros...")
        
        except Exception as e:
            logger.error(f"   Error en fila {idx}: {e}")
            continue
    
    conn.commit()
    logger.info(f"\n Datos cargados exitosamente: {registros_insertados:,} registros\n")
    
    return registros_insertados

# Llamar a la función
#conexion = create_db(host, user, password, database)

# Si la conexión fue exitosa, puedes trabajar con la base de datos
#if conexion:
    # Realiza tus operaciones con la base de datos aquí
#    pass

    # cerrar la conexión
#    conexion.close()



