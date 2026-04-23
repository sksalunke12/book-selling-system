import mysql.connector

books = [
    {
        "title": "Mrutyunjay",
        "author": "Shivaji Sawant",
        "price": 500.0,
        "discount": 10,
        "description": "A classic Marathi novel about the life of Karna.",
        "image_url": "https://m.media-amazon.com/images/I/71o0W1G2-4L._AC_UF1000,1000_QL80_.jpg",
        "category_id": 1 
    },
    {
        "title": "Chhava",
        "author": "Shivaji Sawant",
        "price": 600.0,
        "discount": 15,
        "description": "Novel based on the life of Chhatrapati Sambhaji Maharaj.",
        "image_url": "https://m.media-amazon.com/images/I/71R2oGEjL2L._AC_UF1000,1000_QL80_.jpg",
        "category_id": 1
    },
    {
        "title": "MPSC Indian Polity",
        "author": "M. Laxmikanth",
        "price": 850.0,
        "discount": 20,
        "description": "Comprehensive guide for Indian Polity.",
        "image_url": "https://m.media-amazon.com/images/I/71bZz+HndnL._AC_UF1000,1000_QL80_.jpg",
        "category_id": 2
    },
    {
        "title": "Wings of Fire",
        "author": "A.P.J. Abdul Kalam",
        "price": 300.0,
        "discount": 5,
        "description": "Autobiography of Dr. A.P.J. Abdul Kalam.",
        "image_url": "https://m.media-amazon.com/images/I/71KKZlVjbwL._AC_UF1000,1000_QL80_.jpg",
        "category_id": 4
    },
    {
        "title": "The God of Small Things",
        "author": "Arundhati Roy",
        "price": 450.0,
        "discount": 25,
        "description": "Winner of the Booker Prize 1997.",
        "image_url": "https://m.media-amazon.com/images/I/91aL+9zKbgL._AC_UF1000,1000_QL80_.jpg",
        "category_id": 5
    },
    {
        "title": "Shiva Trilogy",
        "author": "Amish Tripathi",
        "price": 900.0,
        "discount": 30,
        "description": "The story of Shiva.",
        "image_url": "https://m.media-amazon.com/images/I/81+N-lH0lRL._AC_UF1000,1000_QL80_.jpg",
        "category_id": 6
    }
]

def seed_db():
    conn = mysql.connector.connect(host="localhost",user="root",password="tiger", database="pustak_bhandar")
    cursor = conn.cursor()
    
    # Check if empty
    cursor.execute("SELECT COUNT(*) FROM books")
    count = cursor.fetchone()[0]
    if count == 0:
        query = "INSERT INTO books (title, author, price, discount, description, image_url, category_id) VALUES (%s, %s, %s, %s, %s, %s, %s)"
        for book in books:
            cursor.execute(query, (book["title"], book["author"], book["price"], book["discount"], book["description"], book["image_url"], book["category_id"]))
        conn.commit()
        print(f"Inserted {len(books)} books successfully.")
    else:
        print("Database already contains books.")
        
    cursor.close()
    conn.close()

if __name__ == "__main__":
    seed_db()
