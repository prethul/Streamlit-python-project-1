#!/usr/bin/env python
"""Setup MySQL database for Note Summary and Quiz Generator"""

import mysql.connector
from mysql.connector import Error
import sys

def setup_database():
    """Create MySQL database and tables"""
    
    # Try different password options
    passwords = ["", "root", "123456", "password"]
    connection = None
    
    for password in passwords:
        try:
            print(f"Attempting connection with password: {'(empty)' if not password else password}...")
            connection = mysql.connector.connect(
                host='localhost',
                user='root',
                password=password,
                port=3306,
                autocommit=True
            )
            print(f"✅ Connected successfully with password: {'(empty)' if not password else password}")
            break
        except Error as e:
            print(f"❌ Failed: {str(e)[:60]}")
            continue
    
    if connection is None:
        print("\n❌ Could not connect to MySQL with any default password.")
        print("Please provide your MySQL root password:")
        password = input("Password: ").strip()
        
        try:
            connection = mysql.connector.connect(
                host='localhost',
                user='root',
                password=password,
                port=3306,
                autocommit=True
            )
            print("✅ Connected successfully!")
        except Error as e:
            print(f"❌ Connection failed: {e}")
            return False
    
    try:
        cursor = connection.cursor()
        
        # Create database
        print("\nCreating database 'note_generator'...")
        cursor.execute('''
            CREATE DATABASE IF NOT EXISTS note_generator 
            CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci
        ''')
        print("✅ Database created/verified")
        
        # Select the database
        cursor.execute('USE note_generator')
        
        # Create tables
        print("Creating tables...")
        
        # Users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(100) UNIQUE NOT NULL,
                password VARCHAR(255) NOT NULL,
                email VARCHAR(100) UNIQUE NOT NULL,
                role VARCHAR(50) DEFAULT 'user',
                pictures_used INT DEFAULT 0,
                subscription_status VARCHAR(50) DEFAULT 'free',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_login TIMESTAMP NULL,
                is_active BOOLEAN DEFAULT TRUE,
                INDEX idx_username (username),
                INDEX idx_email (email)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        ''')
        print("✅ Users table created")
        
        # Activities table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS activities (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT NOT NULL,
                activity_type VARCHAR(100),
                image_count INT DEFAULT 1,
                difficulty_level VARCHAR(50),
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                status VARCHAR(50) DEFAULT 'completed',
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
                INDEX idx_user_id (user_id),
                INDEX idx_timestamp (timestamp)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        ''')
        print("✅ Activities table created")
        
        # Subscriptions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS subscriptions (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT NOT NULL,
                plan_type VARCHAR(50),
                payment_status VARCHAR(50) DEFAULT 'pending',
                transaction_id VARCHAR(100) UNIQUE,
                amount DECIMAL(10, 2),
                currency VARCHAR(10) DEFAULT 'USD',
                payment_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                expiry_date TIMESTAMP NULL,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
                INDEX idx_user_id (user_id)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        ''')
        print("✅ Subscriptions table created")
        
        # Create admin user
        print("\nCreating admin account...")
        admin_password = "9f86d081884c7d6d9ffd60814e0f7e4e"  # MD5 hash of "admin"
        try:
            cursor.execute('''
                INSERT INTO users (username, password, email, role, subscription_status)
                VALUES (%s, %s, %s, %s, %s)
            ''', ("admin", admin_password, "admin@app.local", "admin", "premium"))
            print("✅ Admin account created")
        except Error as e:
            if "Duplicate" in str(e):
                print("⚠️ Admin account already exists")
            else:
                raise
        
        cursor.close()
        connection.close()
        
        print("\n" + "="*50)
        print("✅ DATABASE SETUP COMPLETE!")
        print("="*50)
        print("\nYour database 'note_generator' is ready!")
        print("You can now start the Streamlit app.")
        return True
        
    except Error as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    success = setup_database()
    sys.exit(0 if success else 1)
