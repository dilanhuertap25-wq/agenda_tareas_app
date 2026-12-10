import psycopg
from config import DB_CONFIG

with psycopg.connect(**DB_CONFIG) as conexion:
    fila = conexion.execute("SELECT version()").fetchone()
    print("Conexión exitosa:")
    print(fila[0])
    