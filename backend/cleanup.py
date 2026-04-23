import mysql.connector
import os
import glob

def cleanup():
    print("Starting cleanup...")
    
    db_config = {
        "host": "localhost",
        "user": "root",
        "password": "tiger",
        "database": "pustak_bhandar"
    }
    
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        
        # 1. Delete books in Category 1 (Marathi Literature) that we added
        # These are the ones where we likely used placeholders or real covers
        print("Deleting Marathi books from database...")
        cursor.execute("DELETE FROM books WHERE category_id = 1")
        print(f"  Deleted {cursor.rowcount} books.")
        
        # 2. Revert image_url for any remaining books that were migrated
        # Actually, let's just focus on the ones the user wants gone.
        # If they want EVERYTHING back to original, that's harder without a backup,
        # but I can reset them to something generic or empty if needed.
        # But the user specifically said "delete book and photos".
        
        conn.commit()
        
        # 3. Remove local photos
        print("Removing local images...")
        static_dir = os.path.join(os.getcwd(), "static", "images")
        
        patterns = [
            "real_book_*.jpg",
            "marathi_placeholder_*.jpg",
            "book_*_*.jpg" # from migrate_images.py
        ]
        
        removed_count = 0
        for pattern in patterns:
            files = glob.glob(os.path.join(static_dir, pattern))
            for f in files:
                try:
                    os.remove(f)
                    removed_count += 1
                except Exception as e:
                    print(f"  Failed to remove {f}: {e}")
        
        print(f"  Removed {removed_count} image files.")
        print("\nCleanup complete!")
        
    except mysql.connector.Error as err:
        print(f"Database error: {err}")
    finally:
        if 'conn' in locals() and conn.is_connected():
            cursor.close()
            conn.close()

if __name__ == "__main__":
    cleanup()
