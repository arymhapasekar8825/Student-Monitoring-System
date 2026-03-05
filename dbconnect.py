# dbconnect.py
import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password='',
        port=3307,
        database="profile_db"
    )
