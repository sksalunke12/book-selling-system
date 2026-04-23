import mysql.connector

def diagnose_db():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="tiger"
        )
        cursor = connection.cursor()
        cursor.execute("SHOW DATABASES")
        databases = [db[0] for db in cursor.fetchall()]
        print(f"Databases: {databases}")
        
        if "pustak_bhandar" in databases:
            cursor.execute("USE pustak_bhandar")
            cursor.execute("SHOW TABLES")
            tables = [t[0] for t in cursor.fetchall()]
            print(f"Tables in pustak_bhandar: {tables}")
            
            for table in tables:
                cursor.execute(f"SELECT COUNT(*) FROM {table}")
                count = cursor.fetchone()[0]
                print(f"Table '{table}' has {count} rows")
        
        cursor.close()
        connection.close()
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    diagnose_db()
