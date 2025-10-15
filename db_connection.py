import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="ucet4224",  # replace with your actual password
        database="vehicle_db"
    )
