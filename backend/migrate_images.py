import mysql.connector
import urllib.request
import os
import re

def sanitize_filename(filename):
    return re.sub(r'[^\w\-_\. ]', '_', filename)

def migrate_images():
    print("Starting image migration...")
    
    # Configuration
    db_config = {
        "host": "localhost",
        "user": "root",
        "password": "tiger",
        "database": "pustak_bhandar"
    }
    
    static_dir = os.path.join(os.getcwd(), "static", "images")
    if not os.path.exists(static_dir):
        os.makedirs(static_dir)
        print(f"Created directory: {static_dir}")

    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute("SELECT id, title, image_url FROM books")
        books = cursor.fetchall()
        
        success_count = 0
        fail_count = 0
        
        for book in books:
            book_id = book['id']
            title = book['title']
            url = book['image_url']
            
            if not url or url.startswith("/static/"):
                print(f"Skipping {title} (already local or missing URL)")
                continue
                
            print(f"Processing: {title}...")
            
            # Extract extension or default to .jpg
            ext = ".jpg"
            if ".png" in url.lower(): ext = ".png"
            elif ".jpeg" in url.lower(): ext = ".jpeg"
            elif ".webp" in url.lower(): ext = ".webp"
            
            filename = f"book_{book_id}_{sanitize_filename(title).lower().replace(' ', '_')}{ext}"
            filepath = os.path.join(static_dir, filename)
            local_url = f"/static/images/{filename}"
            
            try:
                # Set a user-agent to avoid being blocked by Amazon
                req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                with urllib.request.urlopen(req, timeout=10) as response:
                    with open(filepath, 'wb') as f:
                        f.write(response.read())
                
                # Update database
                cursor.execute("UPDATE books SET image_url = %s WHERE id = %s", (local_url, book_id))
                print(f"  Successfully migrated to {local_url}")
                success_count += 1
            except Exception as e:
                print(f"  Failed to download {url}: {e}")
                fail_count += 1
        
        conn.commit()
        print(f"\nMigration complete!")
        print(f"Successfully migrated: {success_count}")
        print(f"Failed: {fail_count}")
        
    except mysql.connector.Error as err:
        print(f"Database error: {err}")
    finally:
        if 'conn' in locals() and conn.is_connected():
            cursor.close()
            conn.close()

if __name__ == "__main__":
    migrate_images()
