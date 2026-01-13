import psycopg2
import pandas as pd
import os , logging
from psycopg2 import sql, Error


logger = logging.getLogger(__name__)
def create_db(host, user, password, database):
    conexion = None
    try:
        # Conectar a PostgreSQL sin especificar la base de datos (en modo global)
        conexion = psycopg2.connect(
            host=host,
            user=user,
            #password=password
        )
        conexion.autocommit = True
        cursor = conexion.cursor()
        logger.info("Conexión inicial a PostgreSQL exitosa.")  # Mensaje de depuración


        # Intentar crear la base de datos
        try:
            cursor.execute(f"CREATE DATABASE {database}")
            logger.info(f"Base de datos '{database}' creada.")
        except psycopg2.errors.DuplicateDatabase:
            logger.warning(f"La base de datos '{database}' ya existe.")
        
        cursor.close()
        conexion.close()

        # Conectar a la nueva base de datos
        conexion = psycopg2.connect(
            host=host,
            user=user,
            password=password,
            database=database
        )
        cursor = conexion.cursor()
        logger.info(f"Conexión a la base de datos '{database}' exitosa.")  # Mensaje de depuración

        # Crear las tablas en la nueva base de datos
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS contenido (
                id SERIAL PRIMARY KEY,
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
                id SERIAL PRIMARY KEY,
                contenido_id INT,
                pais VARCHAR(255) NOT NULL,
                FOREIGN KEY (contenido_id) REFERENCES contenido(id)
            )
        ''')

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS generos (
                id SERIAL PRIMARY KEY,
                contenido_id INT,
                genero VARCHAR(255) NOT NULL,
                FOREIGN KEY (contenido_id) REFERENCES contenido(id)
            )
        ''')

        conexion.commit()
        print(f"Tablas creadas: contenido, paises, generos\n")
        
        return conexion

    except Error as e:
        logger.error(f"Error al conectar a la base de datos: {e}")
        if conexion:
            conexion.close()
        return None

    


def cargar_datos(df: pd.DataFrame, conn):
    """Inserta datos en las tablas"""
    print("="*60)
    print("CARGANDO DATOS A LA BASE")
    print("="*60)
    
    cursor = conn.cursor()
    registros_insertados = 0
    
    for idx, row in df.iterrows():
        # Verificar si hay valores NaN y mostrarlos
        if row.isnull().any():
            print(f"Fila {idx} contiene NaN: {row}")
        try:
            # 1. Insertar en tabla contenido
            cursor.execute('''
                INSERT INTO contenido 
                (show_id, titulo, tipo, director, elenco, fecha_agregado, 
                año_lanzamiento, rating, duracion, descripcion)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (show_id) DO NOTHING
                RETURNING id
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
            contenido_id = cursor.lastrowid if cursor.lastrowid else None
            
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
                logger.info(f"Procesados: {registros_insertados:,} registros...")
        
        except Exception as e:
            logger.error(f"Error en fila {idx}: {e}")
            continue
    
    conn.commit()
    logger.info(f"\nDatos cargados exitosamente: {registros_insertados:,} registros\n")
    
    return registros_insertados
