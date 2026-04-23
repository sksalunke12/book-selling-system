import mysql.connector
import requests
import os
import time

def fetch_real_covers():
    print("Starting real cover fetch via Google Books API...")
    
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
        cursor = conn.cursor(dictionary=True)
        
        # Focus on Marathi books first or all books with placeholders
        cursor.execute("SELECT id, title, author FROM books WHERE image_url LIKE '%placeholder%'")
        books = cursor.fetchall()
        
        print(f"Found {len(books)} books needing real covers.")
        
        success_count = 0
        fail_count = 0
        
        for book in books:
            book_id = book['id']
            title = book['title']
            author = book['author']
            
            # Simplified title for searching
            clean_title = title.split('Vol')[0].split('-')[0].strip()
            
            search_queries = [
                f"intitle:{clean_title}+inauthor:{author}",
                f"intitle:{clean_title}",
                f"{clean_title} {author}"
            ]
            
            found = False
            for query in search_queries:
                print(f"  Searching with: {query}...")
                url = f"https://www.googleapis.com/books/v1/volumes?q={query}&maxResults=1"
                
                try:
                    response = requests.get(url, timeout=10)
                    data = response.json()
                    
                    if "items" in data:
                        volume_info = data["items"][0]["volumeInfo"]
                        if "imageLinks" in volume_info:
                            img_url = volume_info["imageLinks"].get("thumbnail")
                            
                            # Upgrade quality if possible
                            img_url = img_url.replace("&zoom=1", "&zoom=2").replace("http://", "https://")
                            
                            filename = f"real_book_{book_id}.jpg"
                            filepath = os.path.join(static_dir, filename)
                            
                            img_res = requests.get(img_url, timeout=10)
                            if img_res.status_code == 200:
                                with open(filepath, 'wb') as f:
                                    f.write(img_res.content)
                                    
                                local_url = f"/static/images/{filename}"
                                cursor.execute("UPDATE books SET image_url = %s WHERE id = %s", (local_url, book_id))
                                print(f"    SUCCESS: Saved to {local_url}")
                                success_count += 1
                                found = True
                                break
                except Exception as e:
                    print(f"    Error in query: {e}")
                
                time.sleep(0.5) # small delay between queries
            
            if not found:
                print(f"    FAILED: No cover found for {title}")
                fail_count += 1
                
            # Rate limiting safety for the overall loop
            time.sleep(1)
            
        conn.commit()
        print(f"\nBatch complete!")
        print(f"Successfully updated: {success_count}")
        print(f"Failed/Skipped: {fail_count}")
        
    except Exception as e:
        print(f"General error: {e}")
    finally:
        if 'conn' in locals() and conn.is_connected():
            cursor.close()
            conn.close()

if __name__ == "__main__":
    fetch_real_covers()
