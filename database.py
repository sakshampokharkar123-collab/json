import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="123456789"
    )

    if connection.is_connected():
        print("MySQL Connected Successfully!")
        cursor = connection.cursor()
        cursor.execute("create database saksham_db")
        print("Database Created Successfully!")

except Error as e:
     print(f"Error occurred - {e}")    

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("Connection Closed")







        