import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
import os

load_dotenv()  # carga las variables del archivo .env

def get_connection():
    try:
        return mysql.connector.connect(
            host     = os.getenv("DB_HOST"),
            user     = os.getenv("DB_USER"),
            password = os.getenv("DB_PASSWORD"),
            database = os.getenv("DB_NAME")
        )
    except Error as e:
        print(f"Error de conexión: {e}")
        raise  # propaga el error, no retorna None