import mysql.connector

def list_books():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="tiger",
            database="pustak_bhandar"
        )
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT id, title, image_url FROM books")
        books = cursor.fetchall()
        for book in books:
            print(f"ID: {book['id']} | Title: {book['title']} | Image: {book['image_url']}")
        cursor.close()
        connection.close()
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    list_books()
