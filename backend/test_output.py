print("### SCRIPT START ###")
import mysql.connector
print("mysql.connector imported")

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="tiger"
    )
    print("Connection established")
    cursor = connection.cursor()
    cursor.execute("SHOW DATABASES")
    print(f"Databases: {cursor.fetchall()}")
    cursor.close()
    connection.close()
except Exception as e:
    print(f"Error: {e}")
print("### SCRIPT END ###")
