-- Create Database
CREATE DATABASE IF NOT EXISTS pustak_bhandar;
USE pustak_bhandar;

-- 1. Users Table
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    mobile VARCHAR(15),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 2. Categories Table
CREATE TABLE IF NOT EXISTS categories (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) UNIQUE NOT NULL
);

-- 3. Books Table
CREATE TABLE IF NOT EXISTS books (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    author VARCHAR(100) NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    cost_price DECIMAL(10, 2) DEFAULT 0,
    stock INT DEFAULT 0,
    is_blocked BOOLEAN DEFAULT FALSE,
    discount INT DEFAULT 0,
    description TEXT,
    image_url TEXT,
    category_id INT,
    FOREIGN KEY (category_id) REFERENCES categories(id) ON DELETE SET NULL
);

-- 4. Orders Table
CREATE TABLE IF NOT EXISTS orders (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    total_amount DECIMAL(10, 2) NOT NULL,
    status VARCHAR(50) DEFAULT 'Pending',
    payment_status VARCHAR(50) DEFAULT 'Unpaid',
    payment_method VARCHAR(50) DEFAULT 'Cash',
    order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    shipping_address TEXT,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- 5. Order Items Table
CREATE TABLE IF NOT EXISTS order_items (
    id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT NOT NULL,
    book_id INT NOT NULL,
    quantity INT DEFAULT 1,
    price DECIMAL(10, 2) NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders(id) ON DELETE CASCADE,
    FOREIGN KEY (book_id) REFERENCES books(id) ON DELETE CASCADE
);

-- Insert Default Categories
INSERT IGNORE INTO categories (name) VALUES 
('Marathi Literature'), 
('MPSC Preparation'), 
('UPSC Preparation'), 
('Autobiography'), 
('Indian Fiction'), 
('Mythology'), 
('Class 10th'), 
('Class 12th Board');

-- 6. Messages Table (Contact Form)
CREATE TABLE IF NOT EXISTS messages (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) NOT NULL,
    phone VARCHAR(20),
    subject VARCHAR(255),
    message TEXT NOT NULL,
    status VARCHAR(50) DEFAULT 'unseen',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Insert Missing Books
INSERT IGNORE INTO books (title, author, price, cost_price, stock, discount, description, image_url, category_id) VALUES 
('The Guide', 'R.K. Narayan', 250.00, 150.00, 50, 10, 'A classic novel about a tour guide transformed into a spiritual guru.', 'https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=600&q=80', 5),
('The God of Small Things', 'Arundhati Roy', 300.00, 180.00, 40, 15, 'A story about childhood experiences and the laws of love in Kerala.', 'https://images.unsplash.com/photo-1512820790803-83ca734da794?w=600&q=80', 5);

-- Update Broken/Placeholder Images with Real Online URLs
UPDATE books SET image_url = 'https://images.unsplash.com/photo-1590595906931-81f04f0ccebb?w=600&q=80' WHERE title = 'Shriman Yogi';
UPDATE books SET image_url = 'https://images.unsplash.com/photo-1516979187457-637abb4f9353?w=600&q=80' WHERE title = 'The Marathas';
UPDATE books SET image_url = 'https://images.unsplash.com/photo-1497633762265-9d179a990aa6?w=600&q=80' WHERE title = 'MPSC General Studies Book 1';
UPDATE books SET image_url = 'https://images.unsplash.com/photo-1524995997946-a1c2e315a42f?w=600&q=80' WHERE title LIKE '%Adhunik%Itihas%';
UPDATE books SET image_url = 'https://images.unsplash.com/photo-1456513080510-7bf3a84b82f8?w=600&q=80' WHERE title = 'Marathi Vyakaran';
UPDATE books SET image_url = 'https://images.unsplash.com/photo-1529651737248-dad5e287768e?w=600&q=80' WHERE title = 'Panchayati Raj';
UPDATE books SET image_url = 'https://images.unsplash.com/photo-1505664194779-8beaceb93744?w=600&q=80' WHERE title = 'Bhartiya Rajya Vyavastha';
UPDATE books SET image_url = 'https://images.unsplash.com/photo-1513475382585-d06e58bcb0e0?w=600&q=80' WHERE title = 'MPSC CSAT Simplified';
UPDATE books SET image_url = 'https://images.unsplash.com/photo-1535905557558-afc4877bc26f?w=600&q=80' WHERE title LIKE 'Objective MPSC%';
UPDATE books SET image_url = 'https://images.unsplash.com/photo-1589829085413-56de8ae18c73?w=600&q=80' WHERE title = 'Human Rights and HRD';
UPDATE books SET image_url = 'https://images.unsplash.com/photo-1450101499163-c8848c66ca85?w=600&q=80' WHERE title = 'Indian Polity';
UPDATE books SET image_url = 'https://images.unsplash.com/photo-1447069387593-a5de0862481e?w=600&q=80' WHERE title = 'A Brief History of Modern India';
UPDATE books SET image_url = 'https://images.unsplash.com/photo-1519681393784-d120267933ba?w=600&q=80' WHERE title LIKE '%Geography%';
UPDATE books SET image_url = 'https://images.unsplash.com/photo-1542601906990-b4d3fb778b09?w=600&q=80' WHERE title = 'Environment';
UPDATE books SET image_url = 'https://images.unsplash.com/photo-1532094349884-543bc11b234d?w=600&q=80' WHERE title LIKE '%Science and Technology%';
UPDATE books SET image_url = 'https://images.unsplash.com/photo-1584433144859-1fc3ab84a9ec?w=600&q=80' WHERE title LIKE 'Ethics%';
-- 7. Admin Users Table
CREATE TABLE IF NOT EXISTS admin_users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Insert Default Admin
INSERT IGNORE INTO admin_users (name, email, password) VALUES 
('Super Admin', 'sksalunke935@gmail.com', 'khandu@123');
