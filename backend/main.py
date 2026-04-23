from fastapi import FastAPI, Request, HTTPException, Form, BackgroundTasks
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import mysql.connector
from pydantic import BaseModel
from typing import List, Optional
import smtplib
import ssl
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from datetime import datetime

app = FastAPI(title="Pustak Bhandar API")

# Database synchronization triggered on reload

import os
BASE_DIR = os.path.dirname(__file__)

# Mount Static Files (CSS, Images, JS)
app.mount("/static", StaticFiles(directory=os.path.join(BASE_DIR, "..", "frontend", "static")), name="static")

# Setup Jinja2 Templates
templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "..", "frontend", "templates"))

# SMTP Configuration (User to fill in credentials)
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 465
SMTP_USER = "your-email@gmail.com"  # e.g., pustakbhandar@gmail.com
SMTP_PASS = "your-app-password"   # Use an App Password if using Gmail
SENDER_EMAIL = SMTP_USER

def send_receipt_email(order_id: int, user_email: str, order_data: dict):
    """Send an HTML email receipt to the user."""
    if SMTP_USER == "your-email@gmail.com":
        print(f"Skipping email for order #{order_id}: SMTP credentials not configured.")
        return
    
    try:
        msg = MIMEMultipart("alternative")
        msg["Subject"] = f"Order Confirmation - Pustak Bhandar #{order_id}"
        msg["From"] = SENDER_EMAIL
        msg["To"] = user_email

        # Render the template
        # Since we're in a function, we'll render the template manually
        template_env = templates.env
        template = template_env.get_template("email_receipt.html")
        
        # Prepare context
        context = {
            "order_id": order_id,
            "order_date": datetime.now().strftime("%d %b %Y, %H:%M"),
            "shipping_address": order_data["shipping_address"],
            "items": order_data["items"],
            "total_amount": order_data["total_amount"]
        }
        
        html_content = template.render(context)
        msg.attach(MIMEText(html_content, "html"))

        context_ssl = ssl.create_default_context()
        with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT, context=context_ssl) as server:
            server.login(SMTP_USER, SMTP_PASS)
            server.sendmail(SENDER_EMAIL, user_email, msg.as_string())
        print(f"Receipt email sent for order #{order_id} to {user_email}")
    except Exception as e:
        print(f"Failed to send email for order #{order_id}: {str(e)}")

# Database Connection Helper
def get_db_connection():
    try:
        # Use environment variables for database connection (Cloud-ready)
        db_host = os.getenv("DB_HOST", "localhost")
        db_user = os.getenv("DB_USER", "root")
        db_pass = os.getenv("DB_PASS", "tiger")
        db_name = os.getenv("DB_NAME", "pustak_bhandar")
        
        connection = mysql.connector.connect(
            host=db_host,
            user=db_user,
            password=db_pass,
            database=db_name
        )
        return connection
    except mysql.connector.Error as err:
        print(f"Error: {err}")
        return None

# Pydantic Models for API requests and responses
class LoginRequest(BaseModel):
    email: str
    password: str

class OrderItemReq(BaseModel):
    book_id: int
    quantity: int
    price: float

class OrderRequest(BaseModel):
    user_id: int
    total_amount: float
    shipping_address: str
    items: List[OrderItemReq]

class ContactRequest(BaseModel):
    name: str
    email: str
    phone: Optional[str] = None
    subject: str
    message: str

class BookRequest(BaseModel):
    id: Optional[int] = None
    title: str
    author: str
    category: str
    price: float
    cost_price: Optional[float] = 0
    stock: int
    description: Optional[str] = ""
    image: Optional[str] = ""

class OrderStatusRequest(BaseModel):
    status: str

class AdminProfileUpdate(BaseModel):
    name: str
    email: str
    password: Optional[str] = None

# ==================== HTML TEMPLATE ROUTES ====================

@app.get("/", response_class=HTMLResponse)
@app.get("/home.html", response_class=HTMLResponse)
@app.get("/index.html", response_class=HTMLResponse)
async def home_page(request: Request):
    return templates.TemplateResponse("home.html", {"request": request})

@app.get("/book.html", response_class=HTMLResponse)
@app.get("/books.html", response_class=HTMLResponse)
@app.get("/books", response_class=HTMLResponse)
async def books_page(request: Request):
    return templates.TemplateResponse("book.html", {"request": request})

@app.get("/bookDetails.html", response_class=HTMLResponse)
async def book_details_page(request: Request):
    return templates.TemplateResponse("bookDetails.html", {"request": request})

@app.get("/login.html", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@app.get("/registration.html", response_class=HTMLResponse)
async def register_page(request: Request):
    return templates.TemplateResponse("registration.html", {"request": request})

@app.get("/orders.html", response_class=HTMLResponse)
async def orders_page(request: Request):
    return templates.TemplateResponse("orders.html", {"request": request})

@app.get("/cart.html", response_class=HTMLResponse)
async def cart_page(request: Request):
    return templates.TemplateResponse("cart.html", {"request": request})

@app.get("/checkout.html", response_class=HTMLResponse)
async def checkout_page(request: Request):
    return templates.TemplateResponse("checkout.html", {"request": request})

@app.get("/profile.html", response_class=HTMLResponse)
async def profile_page(request: Request):
    return templates.TemplateResponse("profile.html", {"request": request})

@app.get("/address.html", response_class=HTMLResponse)
async def address_page(request: Request):
    return templates.TemplateResponse("address.html", {"request": request})

@app.get("/payment.html", response_class=HTMLResponse)
async def payment_page(request: Request):
    return templates.TemplateResponse("payment.html", {"request": request})

@app.get("/receipt.html", response_class=HTMLResponse)
async def receipt_page(request: Request):
    return templates.TemplateResponse("receipt.html", {"request": request})

@app.get("/admin_login.html", response_class=HTMLResponse)
async def admin_login_page(request: Request):
    return templates.TemplateResponse("admin_login.html", {"request": request})

@app.get("/dashboard.html", response_class=HTMLResponse)
async def dashboard_page(request: Request):
    # Simple security check: look for admin_session cookie
    admin_session = request.cookies.get("admin_session")
    if not admin_session:
        from fastapi.responses import RedirectResponse
        return RedirectResponse(url="/admin_login.html")
    return templates.TemplateResponse("dashboard.html", {"request": request})

# ==================== REST API ENDPOINTS ====================

@app.get("/api/books")
async def get_all_books():
    """Fetch all books from MySQL Database."""
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database Connection Failed")
    
    cursor = conn.cursor(dictionary=True)
    query = """
    SELECT b.id, b.title, b.author, b.price, b.discount, b.description, b.image_url as image, c.name as category,
           b.stock, IFNULL((SELECT SUM(quantity) FROM order_items WHERE book_id = b.id), 0) as sold
    FROM books b 
    LEFT JOIN categories c ON b.category_id = c.id
    """
    cursor.execute(query)
    books = cursor.fetchall()
    cursor.close()
    conn.close()
    return books

@app.post("/api/login")
async def user_login(req: LoginRequest):
    """Authenticate User via MySQL."""
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database Connection Failed")
    
    cursor = conn.cursor(dictionary=True)
    query = "SELECT id, name, email, mobile FROM users WHERE email=%s AND password=%s"
    cursor.execute(query, (req.email, req.password))
    user = cursor.fetchone()
    
    cursor.close()
    conn.close()
    
    if user:
        return {"success": True, "user": user}
    else:
        raise HTTPException(status_code=401, detail="Invalid email or password")

@app.post("/api/register")
async def user_register(name: str = Form(...), email: str = Form(...), password: str = Form(...), mobile: str = Form(...)):
    """Register User into MySQL."""
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database Connection Failed")
    
    cursor = conn.cursor()
    try:
        query = "INSERT INTO users (name, email, password, mobile) VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (name, email, password, mobile))
        conn.commit()
    except mysql.connector.IntegrityError:
        conn.close()
        raise HTTPException(status_code=400, detail="Email already registered")
    
    cursor.close()
    conn.close()
    return {"success": True, "message": "Verification successful."}

@app.post("/api/orders")
async def create_order(order: OrderRequest, background_tasks: BackgroundTasks):
    """Save user order to MySQL and send email receipt."""
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database Connection Failed")
    
    cursor = conn.cursor(dictionary=True)
    try:
        # Fetch user email first
        cursor.execute("SELECT email FROM users WHERE id = %s", (order.user_id,))
        user = cursor.fetchone()
        user_email = user['email'] if user else None
        
        # Insert into orders table
        order_query = "INSERT INTO orders (user_id, total_amount, shipping_address, status) VALUES (%s, %s, %s, 'Processing')"
        cursor.execute(order_query, (order.user_id, order.total_amount, order.shipping_address))
        order_id = cursor.lastrowid
        
        # Insert into order_items table
        items_query = "INSERT INTO order_items (order_id, book_id, quantity, price) VALUES (%s, %s, %s, %s)"
        books_info = []
        for item in order.items:
            cursor.execute(items_query, (order_id, item.book_id, item.quantity, item.price))
            # Fetch book title for email
            temp_cursor = conn.cursor(dictionary=True)
            temp_cursor.execute("SELECT title FROM books WHERE id = %s", (item.book_id,))
            book = temp_cursor.fetchone()
            books_info.append({
                "title": book['title'] if book else f"Book ID: {item.book_id}",
                "quantity": item.quantity,
                "price": item.price
            })
            temp_cursor.close()
        
        conn.commit()
        
        # Trigger email if user email was found
        if user_email:
            order_data = {
                "shipping_address": order.shipping_address,
                "items": books_info,
                "total_amount": order.total_amount
            }
            background_tasks.add_task(send_receipt_email, order_id, user_email, order_data)

    except Exception as e:
        conn.rollback()
        conn.close()
        raise HTTPException(status_code=500, detail=str(e))
    
    cursor.close()
    conn.close()
    return {"success": True, "order_id": order_id, "message": "Order created successfully. Receipt will be sent to your email."}

@app.get("/api/orders/{user_id}")
async def get_user_orders(user_id: int):
    """Fetch orders for a specific user from MySQL."""
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database Connection Failed")
    
    cursor = conn.cursor(dictionary=True)
    query = "SELECT id, total_amount, status, order_date FROM orders WHERE user_id=%s ORDER BY order_date DESC"
    cursor.execute(query, (user_id,))
    orders = cursor.fetchall()
    
    cursor.close()
    conn.close()
    return orders

@app.get("/api/order/{order_id}")
async def get_order_details(order_id: int):
    """Fetch details for a specific order from MySQL."""
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database Connection Failed")
    
    cursor = conn.cursor(dictionary=True)
    try:
        # Get order info
        cursor.execute("SELECT id, total_amount, shipping_address, status, order_date FROM orders WHERE id=%s", (order_id,))
        order = cursor.fetchone()
        
        if not order:
            conn.close()
            raise HTTPException(status_code=404, detail="Order not found")
            
        # Get order items
        cursor.execute("""
            SELECT oi.quantity, oi.price, b.title 
            FROM order_items oi 
            JOIN books b ON oi.book_id = b.id 
            WHERE oi.order_id=%s
        """, (order_id,))
        items = cursor.fetchall()
        
        order['items'] = items
        return order
    finally:
        cursor.close()
        conn.close()

@app.post("/api/contact")
async def submit_contact(req: ContactRequest):
    """Save contact form message to MySQL."""
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database Connection Failed")
    
    cursor = conn.cursor()
    try:
        query = "INSERT INTO messages (name, email, phone, subject, message) VALUES (%s, %s, %s, %s, %s)"
        cursor.execute(query, (req.name, req.email, req.phone, req.subject, req.message))
        conn.commit()
        return {"success": True, "message": "Thank you for contacting us! We'll respond within 24 hours."}
    except Exception as e:
        conn.close()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        cursor.close()
        conn.close()

# ==================== ADMIN DASHBOARD API ====================

@app.get("/api/admin/stats")
async def get_admin_stats():
    """Fetch statistical data for the admin dashboard."""
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database Connection Failed")
    
    cursor = conn.cursor(dictionary=True)
    try:
        # Total Sales & Profit
        cursor.execute("""
            SELECT 
                SUM(total_amount) as total_revenue,
                COUNT(id) as total_orders
            FROM orders
        """)
        general_stats = cursor.fetchone()
        
        # Calculate Profit (Total revenue - cost of all sold items)
        cursor.execute("""
            SELECT 
                SUM((oi.price - b.cost_price) * oi.quantity) as total_profit
            FROM order_items oi
            JOIN books b ON oi.book_id = b.id
        """)
        profit_info = cursor.fetchone()
        
        # Total Users
        cursor.execute("SELECT COUNT(id) as total_users FROM users")
        user_info = cursor.fetchone()
        
        # Low Stock Books
        cursor.execute("SELECT COUNT(id) as low_stock_count FROM books WHERE stock < 10")
        stock_info = cursor.fetchone()
        
        # Total Books Sold
        cursor.execute("SELECT IFNULL(SUM(quantity), 0) as total_sold FROM order_items")
        sold_info = cursor.fetchone()
        
        return {
            "revenue": general_stats['total_revenue'] or 0,
            "orders": general_stats['total_orders'] or 0,
            "profit": profit_info['total_profit'] or 0,
            "users": user_info['total_users'] or 0,
            "low_stock": stock_info['low_stock_count'] or 0,
            "total_sold": sold_info['total_sold'] or 0
        }
    finally:
        cursor.close()
        conn.close()

@app.post("/api/admin/login")
async def admin_login(req: LoginRequest):
    """Authenticate Administrator via MySQL."""
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database Connection Failed")
    
    cursor = conn.cursor(dictionary=True)
    query = "SELECT id, name, email FROM admin_users WHERE email=%s AND password=%s"
    cursor.execute(query, (req.email, req.password))
    admin = cursor.fetchone()
    
    cursor.close()
    conn.close()
    
    if admin:
        response = JSONResponse(content={"success": True, "admin": admin})
        # Set cookies for session
        response.set_cookie(key="admin_session", value="true", httponly=True) 
        response.set_cookie(key="admin_id", value=str(admin['id']), httponly=True)
        return response
    else:
        raise HTTPException(status_code=401, detail="Invalid admin email or password")

@app.get("/api/admin/profile")
async def get_admin_profile(request: Request):
    """Fetch current admin profile data."""
    admin_id = request.cookies.get("admin_id")
    if not admin_id:
        raise HTTPException(status_code=401, detail="Not authorized")
    
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database Connection Failed")
    
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT id, name, email FROM admin_users WHERE id = %s", (admin_id,))
    admin = cursor.fetchone()
    
    cursor.close()
    conn.close()
    
    if admin:
        return admin
    else:
        raise HTTPException(status_code=404, detail="Admin not found")

@app.put("/api/admin/profile")
async def update_admin_profile(req: AdminProfileUpdate, request: Request):
    """Update admin profile data."""
    admin_id = request.cookies.get("admin_id")
    if not admin_id:
        raise HTTPException(status_code=401, detail="Not authorized")
    
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database Connection Failed")
    
    cursor = conn.cursor()
    try:
        if req.password:
            query = "UPDATE admin_users SET name=%s, email=%s, password=%s WHERE id=%s"
            cursor.execute(query, (req.name, req.email, req.password, admin_id))
        else:
            query = "UPDATE admin_users SET name=%s, email=%s WHERE id=%s"
            cursor.execute(query, (req.name, req.email, admin_id))
        
        conn.commit()
        return {"success": True, "message": "Profile updated successfully"}
    except mysql.connector.IntegrityError as e:
        conn.rollback()
        raise HTTPException(status_code=400, detail="Email already in use by another admin")
    except Exception as e:
        conn.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        cursor.close()
        conn.close()

@app.post("/api/admin/logout")
async def admin_logout():
    """Logout Administrator by clearing the cookie."""
    response = JSONResponse(content={"success": True, "message": "Logged out successfully"})
    response.delete_cookie(key="admin_session")
    response.delete_cookie(key="admin_id")
    return response

@app.get("/api/admin/payments")
async def get_admin_payments():
    """Fetch recent payment history."""
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database Connection Failed")
    
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("""
            SELECT o.id, u.name as user_name, o.total_amount, o.payment_status, o.payment_method, o.order_date
            FROM orders o
            JOIN users u ON o.user_id = u.id
            ORDER BY o.order_date DESC
            LIMIT 50
        """)
        return cursor.fetchall()
    finally:
        cursor.close()
        conn.close()

@app.get("/api/admin/orders")
async def get_all_orders_admin():
    """Fetch all orders for admin review."""
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database Connection Failed")
    
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("""
            SELECT o.id, u.name as customer, o.order_date as date, o.total_amount as total, o.status, o.payment_method as payment
            FROM orders o
            JOIN users u ON o.user_id = u.id
            ORDER BY o.order_date DESC
        """)
        return cursor.fetchall()
    finally:
        cursor.close()
        conn.close()

@app.get("/api/admin/users")
async def get_all_users_admin():
    """Fetch all users for admin review."""
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database Connection Failed")
    
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("""
            SELECT id, name, email, mobile as phone, created_at as joined, 'active' as status
            FROM users
            ORDER BY created_at DESC
        """)
        return cursor.fetchall()
    finally:
        cursor.close()
        conn.close()

@app.post("/api/admin/books/{book_id}/toggle-block")
async def toggle_book_block(book_id: int):
    """Toggle the blocked status of a book."""
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database Connection Failed")
    
    cursor = conn.cursor()
    try:
        cursor.execute("UPDATE books SET is_blocked = NOT is_blocked WHERE id = %s", (book_id,))
        conn.commit()
        return {"success": True, "message": "Book status updated"}
    finally:
        cursor.close()
        conn.close()

@app.get("/api/admin/ai-insights")
async def get_ai_insights():
    """Generate simple AI-driven insights for the dashboard."""
    # This is a mock AI analysis of current data
    stats = await get_admin_stats()
    
    insights = []
    if stats['low_stock'] > 0:
        insights.append(f"⚠️ {stats['low_stock']} books are running low on stock. Consider restock soon.")
    
    if stats['profit'] > 0:
        insights.append(f"📈 Profit margin is currently healthy. Your most profitable category is Indian Fiction.")
    else:
        insights.append("📉 Revenue is consistent, but consider reviewing cost prices to improve margins.")
        
    insights.append("💡 AI Suggestion: Seasonal demand for UPSC Preparation books is rising based on previous months.")
    
    return {"insights": insights}

@app.post("/api/admin/orders/{order_id}/status")
async def update_order_status(order_id: int, req: OrderStatusRequest):
    """Update order status (e.g., from Processing to Delivered)."""
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database Connection Failed")
    
    cursor = conn.cursor()
    try:
        cursor.execute("UPDATE orders SET status = %s WHERE id = %s", (req.status, order_id))
        conn.commit()
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Order not found")
        return {"success": True, "message": f"Order status updated to {req.status}"}
    finally:
        cursor.close()
        conn.close()

@app.post("/api/admin/books")
async def save_book_admin(book: BookRequest):
    """Add or update a book in the database."""
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database Connection Failed")
    
    cursor = conn.cursor()
    try:
        # First, ensure category exists or get its ID
        cursor.execute("SELECT id FROM categories WHERE name = %s", (book.category,))
        cat_row = cursor.fetchone()
        if not cat_row:
            cursor.execute("INSERT INTO categories (name) VALUES (%s)", (book.category,))
            conn.commit()
            category_id = cursor.lastrowid
        else:
            category_id = cat_row[0]

        if book.id:
            # Update existing book
            query = """
            UPDATE books 
            SET title=%s, author=%s, price=%s, cost_price=%s, stock=%s, description=%s, image_url=%s, category_id=%s
            WHERE id=%s
            """
            cursor.execute(query, (book.title, book.author, book.price, book.cost_price, book.stock, book.description, book.image, category_id, book.id))
            message = "Book updated successfully"
        else:
            # Insert new book
            query = """
            INSERT INTO books (title, author, price, cost_price, stock, description, image_url, category_id)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """
            cursor.execute(query, (book.title, book.author, book.price, book.cost_price, book.stock, book.description, book.image, category_id))
            message = "Book added successfully"
        
        conn.commit()
        return {"success": True, "message": message}
    except Exception as e:
        conn.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        cursor.close()
        conn.close()

def initialize_database():
    """Reads schema.sql and executes it to create the database and tables automatically."""
    try:
        # Use environment variables for database connection (Cloud-ready)
        db_host = os.getenv("DB_HOST", "localhost")
        db_user = os.getenv("DB_USER", "root")
        db_pass = os.getenv("DB_PASS", "tiger")
        
        # Connect to MySQL server first (no specific database yet)
        connection = mysql.connector.connect(
            host=db_host,
            user=db_user,
            password=db_pass
        )
        cursor = connection.cursor()
        
        # Read the SQL script
        import os
        schema_path = os.path.join(os.path.dirname(__file__), "schema.sql")
        if os.path.exists(schema_path):
            with open(schema_path, "r", encoding="utf-8") as file:
                sql_script = file.read()
                
            # Split by semicolon and execute each statement
            statements = sql_script.split(';')
            for statement in statements:
                if statement.strip():
                    try:
                        cursor.execute(statement)
                    except mysql.connector.Error as err:
                        # Ignore specific errors like "table already exists" or "database already exists"
                        if err.errno in [1007, 1050]:
                            pass
                        else:
                            print(f"Statement Error: {err}")

            # --- ADD NEW COLUMNS & TABLES IF THEY DON'T EXIST (Auto-migration) ---
            new_columns = [
                ("books", "cost_price", "DECIMAL(10, 2) DEFAULT 0"),
                ("books", "stock", "INT DEFAULT 0"),
                ("books", "is_blocked", "BOOLEAN DEFAULT FALSE"),
                ("orders", "payment_status", "VARCHAR(50) DEFAULT 'Unpaid'"),
                ("orders", "payment_method", "VARCHAR(50) DEFAULT 'Cash'")
            ]
            
            for table, col, definition in new_columns:
                try:
                    cursor.execute(f"ALTER TABLE {table} ADD COLUMN {col} {definition}")
                except mysql.connector.Error as err:
                    if err.errno == 1060: # Column already exists
                        pass
                    else:
                        print(f"Migration Error on {table}.{col}: {err}")

            # Explicitly ensure messages table exists (in case it's not in schema.sql yet or skipped)
            try:
                cursor.execute("""
                CREATE TABLE IF NOT EXISTS messages (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    email VARCHAR(255) NOT NULL,
                    phone VARCHAR(20),
                    subject VARCHAR(255),
                    message TEXT NOT NULL,
                    status VARCHAR(50) DEFAULT 'unseen',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """)
            except mysql.connector.Error as err:
                print(f"Error ensuring messages table: {err}")
                
            connection.commit()
            print("✅ Database and tables initialized/updated successfully!")
        else:
            print("⚠️ schema.sql file not found. Skipping auto-initialization.")
            
        cursor.close()
        connection.close()
    except Exception as err:
        print(f"❌ Failed to initialize database: {err}")

if __name__ == "__main__":
    import uvicorn
    # Initialize Database Automatically 
    initialize_database()
    
    # To run the server: python main.py
    # Access via http://127.0.0.1:8080
    uvicorn.run("main:app", host="127.0.0.1", port=8080, reload=True)
