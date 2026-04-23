import mysql.connector
import requests
import os
import time

def retry_covers():
    print("Retrying missing covers...")
    
    db_config = {
        "host": "localhost",
        "user": "root",
        "password": "tiger",
        "database": "pustak_bhandar"
    }
    
    static_dir = os.path.join(os.getcwd(), "static", "images")

    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute("SELECT id, title, author FROM books WHERE image_url = '/static/images/placeholder.jpg'")
        books = cursor.fetchall()
        
        print(f"Retrying {len(books)} books...")
        
        updated = 0
        for book in books:
            book_id = book['id']
            title = book['title']
            author = book['author']
            
            # Clean title: keep it simple
            clean_title = title.split('2024')[0].split('Simplified')[0].strip()
            
            # Try 3 different search variations
            queries = [
                f"intitle:{clean_title}+inauthor:{author}",
                f"{clean_title} {author}",
                f"topic:{clean_title}"
            ]
            
            found = False
            for query in queries:
                api_url = f"https://www.googleapis.com/books/v1/volumes?q={query}&maxResults=1"
                try:
                    res = requests.get(api_url, timeout=10)
                    data = res.json()
                    if "items" in data:
                        img_url = data["items"][0]["volumeInfo"].get("imageLinks", {}).get("thumbnail")
                        if img_url:
                            img_url = img_url.replace("http://", "https://").replace("&zoom=1", "&zoom=2")
                            img_data = requests.get(img_url, timeout=10).content
                            
                            filename = f"curated_retry_{book_id}.jpg"
                            with open(os.path.join(static_dir, filename), 'wb') as f:
                                f.write(img_data)
                            
                            local_url = f"/static/images/{filename}"
                            cursor.execute("UPDATE books SET image_url = %s WHERE id = %s", (local_url, book_id))
                            print(f"  SUCCESS for {title}: {local_url}")
                            updated += 1
                            found = True
                            break
                except:
                    pass
                time.sleep(1) # Delay between queries
                
            if not found:
                print(f"  Still no cover for {title}")
                
            # Rate limit safety
            time.sleep(1)

        conn.commit()
        print(f"\nRetry complete! Updated {updated} more books.")
        
    except Exception as e:
        print(f"Error: {e}")
    finally:
        if 'conn' in locals() and conn.is_connected():
            cursor.close()
            conn.close()

if __name__ == "__main__":
    retry_covers()
