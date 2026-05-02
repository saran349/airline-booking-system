import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",   # 🔴 change this
        database="airline_db",
        port=3306
    )