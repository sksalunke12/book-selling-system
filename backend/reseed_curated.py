import mysql.connector
import requests
import os
import time
import glob

def reseed_curated():
    print("Starting curated reseed (Fresh Start)...")
    
    db_config = {
        "host": "localhost",
        "user": "root",
        "password": "tiger",
        "database": "pustak_bhandar"
    }
    
    static_dir = os.path.join(os.getcwd(), "static", "images")
    if not os.path.exists(static_dir):
        os.makedirs(static_dir)

    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        
        # 1. Wipe current books
        print("Wiping existing books and categories...")
        cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
        cursor.execute("TRUNCATE TABLE order_items")
        cursor.execute("DELETE FROM books")
        cursor.execute("DELETE FROM categories")
        cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
        
        # 2. Add New Categories
        categories = [
            "Maratha History",
            "Indian History",
            "MPSC Preparation",
            "UPSC Preparation"
        ]
        
        cat_map = {}
        for name in categories:
            cursor.execute("INSERT INTO categories (name) VALUES (%s)", (name,))
            cat_map[name] = cursor.lastrowid
            
        # 3. Define 40 Curated Books (10 per category)
        books_to_add = [
            # Maratha History
            {"cat": "Maratha History", "title": "Shriman Yogi", "author": "Ranjit Desai", "price": 850, "desc": "Legendary biography of Shivaji Maharaj."},
            {"cat": "Maratha History", "title": "Chhava", "author": "Shivaji Sawant", "price": 750, "desc": "Epic novel on Chhatrapati Sambhaji Maharaj."},
            {"cat": "Maratha History", "title": "Raja Shivchatrapati", "author": "Babasaheb Purandare", "price": 1200, "desc": "Comprehensive history of Shivaji Maharaj."},
            {"cat": "Maratha History", "title": "Sambhaji", "author": "Vishwas Patil", "price": 680, "desc": "Historical novel on the life of Sambhaji Maharaj."},
            {"cat": "Maratha History", "title": "Panipat", "author": "Vishwas Patil", "price": 650, "desc": "Detailed account of the Third Battle of Panipat."},
            {"cat": "Maratha History", "title": "Swami", "author": "Ranjit Desai", "price": 550, "desc": "Life of Peshwa Madhavrao I."},
            {"cat": "Maratha History", "title": "Rau", "author": "N. S. Inamdar", "price": 490, "desc": "The story of Peshwa Bajirao I and Mastani."},
            {"cat": "Maratha History", "title": "Shivaji: The Great Maratha", "author": "Ranjit Desai", "price": 950, "desc": "English translation of Shriman Yogi."},
            {"cat": "Maratha History", "title": "The Marathas", "author": "Stewart Gordon", "price": 400, "desc": "A scholarly overview of Maratha history."},
            {"cat": "Maratha History", "title": "Shivaji and His Times", "author": "Jadunath Sarkar", "price": 350, "desc": "Classical historical analysis by Jadunath Sarkar."},

            # Indian History
            {"cat": "Indian History", "title": "Discovery of India", "author": "Jawaharlal Nehru", "price": 500, "desc": "A classic overview of Indian history and culture."},
            {"cat": "Indian History", "title": "India After Gandhi", "author": "Ramachandra Guha", "price": 800, "desc": "History of the world's largest democracy."},
            {"cat": "Indian History", "title": "An Era of Darkness", "author": "Shashi Tharoor", "price": 450, "desc": "The British Empire in India."},
            {"cat": "Indian History", "title": "The Wonder That Was India", "author": "A.L. Basham", "price": 600, "desc": "Survey of the culture of the Indian sub-continent."},
            {"cat": "Indian History", "title": "Ancient India", "author": "R.S. Sharma", "price": 300, "desc": "Comprehensive guide to ancient Indian history."},
            {"cat": "Indian History", "title": "Medieval India", "author": "Satish Chandra", "price": 350, "desc": "Detailed study of India's medieval period."},
            {"cat": "Indian History", "title": "India's Struggle for Independence", "author": "Bipan Chandra", "price": 400, "desc": "Chronicle of the freedom movement."},
            {"cat": "Indian History", "title": "The Last Mughal", "author": "William Dalrymple", "price": 550, "desc": "The fall of a dynasty in Delhi, 1857."},
            {"cat": "Indian History", "title": "Land of the Seven Rivers", "author": "Sanjeev Sanyal", "price": 420, "desc": "History of India's geography."},
            {"cat": "Indian History", "title": "Our Constitution", "author": "Subhash Kashyap", "price": 250, "desc": "Understanding the foundation of modern India."},

            # MPSC
            {"cat": "MPSC Preparation", "title": "MPSC General Studies Book 1", "author": "K'Sagar", "price": 600, "desc": "Comprehensive guide for MPSC Prelims."},
            {"cat": "MPSC Preparation", "title": "Adhunik महाराष्ट्राचा Itihas", "author": "S.S. Gathal", "price": 450, "desc": "Detailed history of modern Maharashtra."},
            {"cat": "MPSC Preparation", "title": "Marathi Vyakaran", "author": "Mora Walimbe", "price": 300, "desc": "Standard reference for Marathi grammar."},
            {"cat": "MPSC Preparation", "title": "Panchayati Raj", "author": "Kishor Lavate", "price": 350, "desc": "Essential for MPSC political science section."},
            {"cat": "MPSC Preparation", "title": "Bhartiya Rajya Vyavastha", "author": "M. Laxmikanth", "price": 700, "desc": "Marathi translation of the polity bible."},
            {"cat": "MPSC Preparation", "title": "MPSC CSAT Simplified", "author": "Abhijit Gunde", "price": 500, "desc": "Guide to solving CSAT effectively."},
            {"cat": "MPSC Preparation", "title": "Maharashtra Bhugol", "author": "A.B. Savadi", "price": 400, "desc": "Geography of Maharashtra for competitive exams."},
            {"cat": "MPSC Preparation", "title": "Economics for MPSC", "author": "Kiran Desale", "price": 550, "desc": "Covering Indian and Maharashtra economy."},
            {"cat": "MPSC Preparation", "title": "Objective MPSC 21000+", "author": "Kunal More", "price": 900, "desc": "Practice question bank for MPSC aspirants."},
            {"cat": "MPSC Preparation", "title": "Human Rights and HRD", "author": "IP Singh", "price": 400, "desc": "Key topics for MPSC Mains GS-III."},

            # UPSC
            {"cat": "UPSC Preparation", "title": "Indian Polity", "author": "M. Laxmikanth", "price": 850, "desc": "The most essential book for UPSC Polity."},
            {"cat": "UPSC Preparation", "title": "A Brief History of Modern India", "author": "Spectrum", "price": 350, "desc": "Concise guide for Modern History."},
            {"cat": "UPSC Preparation", "title": "Certificate Physical and Human Geography", "author": "G.C. Leong", "price": 400, "desc": "Standard book for UPSC Geography."},
            {"cat": "UPSC Preparation", "title": "Indian Economy", "author": "Ramesh Singh", "price": 650, "desc": "Comprehensive coverage of Indian economics."},
            {"cat": "UPSC Preparation", "title": "Environment", "author": "Shankar IAS", "price": 450, "desc": "Essential guide for ecology and environment."},
            {"cat": "UPSC Preparation", "title": "Science and Technology for Civil Services", "author": "Ravi Agrahari", "price": 550, "desc": "Updates on latest scientific developments."},
            {"cat": "UPSC Preparation", "title": "Ethics, Integrity and Aptitude", "author": "Lexicon", "price": 420, "desc": "Guide for GS Paper IV."},
            {"cat": "UPSC Preparation", "title": "India Year Book 2024", "author": "Publications Division", "price": 350, "desc": "Official data and schemes of the government."},
            {"cat": "UPSC Preparation", "title": "Pax Indica", "author": "Shashi Tharoor", "price": 400, "desc": "India and the world in the 21st century."},
            {"cat": "UPSC Preparation", "title": "Essays for Civil Services", "author": "Pulkit Khare", "price": 300, "desc": "Strategies and examples for essay writing."},
        ]
        
        # 4. Cleanup old images
        print("Cleaning up old images...")
        for pattern in ["real_book_*.jpg", "marathi_placeholder_*.jpg", "book_*_*.jpg", "book*.png"]:
            for f in glob.glob(os.path.join(static_dir, pattern)):
                try: os.remove(f)
                except: pass
        
        # 5. Add Books and Fetch Covers
        query = "INSERT INTO books (title, author, price, discount, description, image_url, category_id) VALUES (%s, %s, %s, %s, %s, %s, %s)"
        
        success_count = 0
        for i, b in enumerate(books_to_add):
            print(f"[{i+1}/40] Processing: {b['title']}...")
            
            # Fetch Cover from Google Books
            search_query = f"intitle:{b['title']}+inauthor:{b['author']}"
            api_url = f"https://www.googleapis.com/books/v1/volumes?q={search_query}&maxResults=1"
            
            local_image_path = "/static/images/placeholder.jpg" # Default
            
            try:
                res = requests.get(api_url, timeout=10)
                json_data = res.json()
                if "items" in json_data:
                    img_url = json_data["items"][0]["volumeInfo"].get("imageLinks", {}).get("thumbnail")
                    if img_url:
                        img_url = img_url.replace("http://", "https://").replace("&zoom=1", "&zoom=2")
                        img_data = requests.get(img_url, timeout=10).content
                        
                        filename = f"curated_{i+1}.jpg"
                        with open(os.path.join(static_dir, filename), 'wb') as f:
                            f.write(img_data)
                        local_image_path = f"/static/images/{filename}"
                        success_count += 1
                else:
                    print(f"  No original cover found for {b['title']}. Using default placeholder.")
            except Exception as e:
                print(f"  Error fetching cover for {b['title']}: {e}")
            
            # Insert into DB
            cursor.execute(query, (
                b['title'], b['author'], b['price'], 10, b['desc'], local_image_path, cat_map[b['cat']]
            ))
            
            time.sleep(1) # Rate limit

        conn.commit()
        print(f"\nReseed complete! {success_count}/40 images successfully downloaded.")
        
    except Exception as e:
        print(f"General error: {e}")
    finally:
        if 'conn' in locals() and conn.is_connected():
            cursor.close()
            conn.close()

if __name__ == "__main__":
    reseed_curated()
