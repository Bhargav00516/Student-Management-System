import mysql.connector
from mysql.connector import Error

def create_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",      # Update with your host
            user="root",           # Update with your username
            password="Bhargav@200516",  # Update with your password
            database="student_performance"  # Update with your database name
        )

        if connection.is_connected():
            print("Connected to MySQL database")
            return connection

    except Error as e:
        print(f"Error: {e}")
        return None
