import mysql.connector

def fix_books():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="tiger",
            database="pustak_bhandar"
        )
        cursor = connection.cursor()
        
        # 1. Add Missing Books
        missing_books = [
            ("The Guide", "R.K. Narayan", 250.00, 150.00, 50, 10, "A classic novel about a tour guide transformed into a spiritual guru.", "https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=600&q=80", 5),
            ("The God of Small Things", "Arundhati Roy", 300.00, 180.00, 40, 15, "A story about childhood experiences and the laws of love in Kerala.", "https://images.unsplash.com/photo-1512820790803-83ca734da794?w=600&q=80", 5)
        ]
        
        insert_query = "INSERT IGNORE INTO books (title, author, price, cost_price, stock, discount, description, image_url, category_id) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)"
        cursor.executemany(insert_query, missing_books)
        
        # 2. Update Broken/Placeholder Images
        updates = [
            ("https://images.unsplash.com/photo-1590595906931-81f04f0ccebb?w=600&q=80", "Shriman Yogi"),
            ("https://images.unsplash.com/photo-1516979187457-637abb4f9353?w=600&q=80", "The Marathas"),
            ("https://images.unsplash.com/photo-1497633762265-9d179a990aa6?w=600&q=80", "MPSC General Studies Book 1"),
            ("https://images.unsplash.com/photo-1524995997946-a1c2e315a42f?w=600&q=80", "Adhunik महाराष्ट्राचा Itihas"),
            ("https://images.unsplash.com/photo-1456513080510-7bf3a84b82f8?w=600&q=80", "Marathi Vyakaran"),
            ("https://images.unsplash.com/photo-1529651737248-dad5e287768e?w=600&q=80", "Panchayati Raj"),
            ("https://images.unsplash.com/photo-1505664194779-8beaceb93744?w=600&q=80", "Bhartiya Rajya Vyavastha"),
            ("https://images.unsplash.com/photo-1513475382585-d06e58bcb0e0?w=600&q=80", "MPSC CSAT Simplified"),
            ("https://images.unsplash.com/photo-1535905557558-afc4877bc26f?w=600&q=80", "Objective MPSC 21000+"),
            ("https://images.unsplash.com/photo-1589829085413-56de8ae18c73?w=600&q=80", "Human Rights and HRD"),
            ("https://images.unsplash.com/photo-1450101499163-c8848c66ca85?w=600&q=80", "Indian Polity"),
            ("https://images.unsplash.com/photo-1447069387593-a5de0862481e?w=600&q=80", "A Brief History of Modern India"),
            ("https://images.unsplash.com/photo-1519681393784-d120267933ba?w=600&q=80", "Certificate Physical and Human Geography"),
            ("https://images.unsplash.com/photo-1542601906990-b4d3fb778b09?w=600&q=80", "Environment"),
            ("https://images.unsplash.com/photo-1532094349884-543bc11b234d?w=600&q=80", "Science and Technology for Civil Services"),
            ("https://images.unsplash.com/photo-1584433144859-1fc3ab84a9ec?w=600&q=80", "Ethics, Integrity and Aptitude"),
            ("https://images.unsplash.com/photo-1491841573634-28140fc7ced7?w=600&q=80", "Our Constitution")
        ]
        
        update_query = "UPDATE books SET image_url = %s WHERE title = %s"
        cursor.executemany(update_query, updates)
        
        connection.commit()
        print(f"✅ Successfully added {cursor.rowcount} missing books and updated images for broken ones!")
        
        cursor.close()
        connection.close()
    except Exception as e:
        print(f"❌ Error fixing books: {e}")

if __name__ == "__main__":
    fix_books()
