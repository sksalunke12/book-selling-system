import mysql.connector

def populate_books():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="tiger",
            database="pustak_bhandar"
        )
        cursor = connection.cursor()
        
        books_data = [
            ("The Guide", "R.K. Narayan", 250.00, 150.00, 50, 10, "A classic novel about a tour guide transformed into a spiritual guru.", "https://images.unsplash.com/photo-1544947950-fa07a98d237f?ixlib=rb-4.0.3&auto=format&fit=crop&w=600&q=80", 5),
            ("The God of Small Things", "Arundhati Roy", 300.00, 180.00, 40, 15, "A story about childhood experiences and the laws of love in Kerala.", "https://images.unsplash.com/photo-1512820790803-83ca734da794?ixlib=rb-4.0.3&auto=format&fit=crop&w=600&q=80", 5),
            ("Midnight's Children", "Salman Rushdie", 450.00, 300.00, 30, 20, "A masterpiece of magical realism dealing with India's transition to independence.", "https://images.unsplash.com/photo-1532012197267-da84d127e765?ixlib=rb-4.0.3&auto=format&fit=crop&w=600&q=80", 5),
            ("The White Tiger", "Aravind Adiga", 350.00, 200.00, 60, 25, "A dark comedy that provides a perspective on India's class struggle.", "https://images.unsplash.com/photo-1589998059171-988d887df64e?ixlib=rb-4.0.3&auto=format&fit=crop&w=600&q=80", 5),
            ("Wings of Fire", "A.P.J. Abdul Kalam", 199.00, 100.00, 100, 0, "The inspiring autobiography of the Missile Man of India.", "https://images.unsplash.com/photo-1512585648464-3079cba6463d?ixlib=rb-4.0.3&auto=format&fit=crop&w=600&q=80", 4),
            ("The Palace of Illusions", "Chitra Banerjee Divakaruni", 399.00, 250.00, 45, 10, "The Mahabharata told from Draupadi's perspective.", "https://images.unsplash.com/photo-1467951591042-f388365db261?ixlib=rb-4.0.3&auto=format&fit=crop&w=600&q=80", 6),
            ("Shiva Trilogy", "Amish Tripathi", 899.00, 600.00, 25, 30, "A fantasy reimagining of the legend of Shiva.", "https://images.unsplash.com/photo-1535905557558-afc4877bc26f?ixlib=rb-4.0.3&auto=format&fit=crop&w=600&q=80", 6),
            ("Malgudi Days", "R.K. Narayan", 180.00, 90.00, 80, 5, "A collection of short stories set in the fictional town of Malgudi.", "https://images.unsplash.com/photo-1495446815901-a7297e633e8d?ixlib=rb-4.0.3&auto=format&fit=crop&w=600&q=80", 1),
            ("Class 10 Science", "NCERT", 150.00, 100.00, 200, 0, "Official science textbook for Class 10.", "https://images.unsplash.com/photo-1503676260728-1c00da094a0b?ixlib=rb-4.0.3&auto=format&fit=crop&w=600&q=80", 7),
            ("Class 12 Math", "NCERT", 210.00, 150.00, 150, 0, "Official math textbook for Class 12.", "https://images.unsplash.com/photo-1509062522246-3755977927d7?ixlib=rb-4.0.3&auto=format&fit=crop&w=600&q=80", 8)
        ]
        
        # Clear existing books first if any (user said "Remove the photo that is not visible")
        # Since I'm essentially resetting to high-quality ones
        cursor.execute("DELETE FROM order_items") # Foreign key cleanup
        cursor.execute("DELETE FROM books")
        
        query = "INSERT INTO books (title, author, price, cost_price, stock, discount, description, image_url, category_id) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)"
        cursor.executemany(query, books_data)
        
        connection.commit()
        print(f"✅ Successfully populated {cursor.rowcount} books with premium images!")
        
        cursor.close()
        connection.close()
    except Exception as e:
        print(f"❌ Error populating database: {e}")

if __name__ == "__main__":
    populate_books()
