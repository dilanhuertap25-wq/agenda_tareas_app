import psycopg
from psycopg.rows import dict_row

from config import DB_CONFIG


def obtener_conexion():
    # dict_row hace que cada fila llegue como diccionario: fila["nombre"]
    return psycopg.connect(**DB_CONFIG, row_factory=dict_row)