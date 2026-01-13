# main.py
import logging , os
from datetime import datetime
from extract_data import extraer_data 
from transform_data import transform_data
from pathlib import Path
#from load_data_DB_Postgrest import cargar_datos , create_db
from load_data_DB_MySQL import create_db,cargar_datos  # 


"""Credenciales si se usa PostgreSQL"""

# Datos de conexión a la base de datos
#host = 'localhost'  # o la IP del servidor
#user = 'postgres'  # tu nombre de usuario
#password = 'yourpassword'  # tu contraseña
#database = 'netflix_titles'  # el nombre de la base de datos

"""Credenciales si se Usa MySQL"""

host = 'localhost'  
user = 'youruser'  # cambiar por el nombre del servidor
password = 'yourpassword'  # Cambiar y poner password de su db
database = 'netflix_titles'  

# Configuración de rutas
BASE_PATH = 'Segundo_Proyecto_Netflix'  
LOGS_PATH = os.path.join(BASE_PATH, 'Logs')  
LOG_FILE = os.path.join(LOGS_PATH, 'etl_netflix.log')  

# Crear carpeta Logs dentro de BASE_PATH si no existe
if not os.path.exists(LOGS_PATH):
    os.makedirs(LOGS_PATH)
    print(f"Carpeta creada: {LOGS_PATH}")


# Configuracion para los Logs 
logging.basicConfig(
    level=logging.INFO, 
    format='%(asctime)s - %(levelname)s - %(message)s',  
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

def ejecutar_pipeline_etl():
    """Ejecuta el pipeline ETL completo"""
    print("\n" + "="*60)
    print("PIPELINE ETL: NETFLIX → SQLite")
    print("="*60)
    print(f" Inicio: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    try:
        # PASO 1: Extract
        df = extraer_data()
        
        # PASO 2: Transform
        df_transformado = transform_data(df)
        
        # PASO 3: Crear db
        conn = create_db(host, user, password, database)
        
        # PASO 4: Load - Insertar datos
        cargar_datos(df_transformado, conn)
        
        # Cerrar conexión
        conn.close()
        
        print("="*60)
        print(" PIPELINE ETL COMPLETADO EXITOSAMENTE")
        print("="*60)
        print(f" Fin: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"\n Base de datos creada: netflix_database.db")
        
    except FileNotFoundError:
        logger.error("\n ERROR: No se encontró 'netflix_titles.csv'")
        
    except Exception as e:
        logger.error(f"\n ERROR: {e}")
        import traceback
        traceback.print_exc()

# Ejecutar el pipeline ETL
if __name__ == "__main__":
    ejecutar_pipeline_etl()