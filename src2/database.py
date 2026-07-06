import psycopg2
from dotenv import load_dotenv
import os
from psycopg2.extras import execute_values

load_dotenv(".env")

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_HOST = os.getenv("DB_HOST")

def inicializarDB():
    conn = psycopg2.connect(host=DB_HOST, dbname=DB_NAME, port=DB_PORT, password=DB_PASSWORD, user=DB_USER)
    return conn

conn = inicializarDB()


def insertarDatos(datos):
    cur = conn.cursor()
    query = "INSERT INTO pisos (titulo, precio, garaje, url, planta, habitaciones, metros_cuadrados, precio_m2, compraAlquiler) VALUES %s"
    execute_values(cur, query, datos)

    conn.commit()
    cur.close()
    print("Datos guardados en la BD")
