import mysql.connector

def fix_image_url_length():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="tiger",
            database="pustak_bhandar"
        )
        cursor = connection.cursor()
        
        print("Altering 'books' table to increase 'image_url' length...")
        cursor.execute("ALTER TABLE books MODIFY COLUMN image_url TEXT;")
        connection.commit()
        print("Successfully updated 'image_url' to TEXT.")
        
    except mysql.connector.Error as err:
        print(f"Error: {err}")
    finally:
        if 'connection' in locals() and connection.is_connected():
            cursor.close()
            connection.close()

if __name__ == "__main__":
    fix_image_url_length()
