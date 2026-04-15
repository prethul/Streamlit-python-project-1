import sqlite3
import hashlib
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
import streamlit as st

class DatabaseManager:
    """Manage SQLite database for users and activities"""
    
    def __init__(self, db_name: str = "app_database.db"):
        self.db_name = db_name
        self.init_database()
    
    def init_database(self):
        """Initialize database tables with corrected schema"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            # Check if users table exists and has correct schema
            cursor.execute("PRAGMA table_info(users)")
            columns = [col[1] for col in cursor.fetchall()]
            
            # If table doesn't have subscription_status, drop and recreate it
            if columns and 'subscription_status' not in columns:
                print("⚠️ Old database schema detected. Dropping and recreating tables...")
                cursor.execute('DROP TABLE IF EXISTS subscriptions')
                cursor.execute('DROP TABLE IF EXISTS activities')
                cursor.execute('DROP TABLE IF EXISTS users')
                conn.commit()
            
            # Users table - includes subscription_status
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    password TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    role TEXT DEFAULT 'user',
                    pictures_used INTEGER DEFAULT 0,
                    subscription_status TEXT DEFAULT 'free',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    last_login TIMESTAMP,
                    is_active BOOLEAN DEFAULT 1
                )
            ''')
            
            # Activities table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS activities (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    activity_type TEXT,
                    description TEXT,
                    image_count INTEGER DEFAULT 1,
                    difficulty_level TEXT,
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    status TEXT DEFAULT 'completed',
                    FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE
                )
            ''')
            
            # Subscriptions table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS subscriptions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    plan_type TEXT,
                    payment_status TEXT DEFAULT 'pending',
                    transaction_id TEXT UNIQUE,
                    amount REAL,
                    currency TEXT DEFAULT 'USD',
                    payment_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    expiry_date TIMESTAMP,
                    FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE
                )
            ''')
            
            # Create admin account
            admin_password = hashlib.sha256("admin123".encode()).hexdigest()
            try:
                cursor.execute('''
                    INSERT INTO users (username, password, email, role, subscription_status)
                    VALUES (?, ?, ?, ?, ?)
                ''', ("admin", admin_password, "admin@app.local", "admin", "premium"))
            except sqlite3.IntegrityError:
                pass  # Admin already exists
            
            conn.commit()
            conn.close()
            print("✅ SQLite Database initialized with corrected schema")
        except Exception as e:
            print(f"❌ Error initializing database: {str(e)}")
            raise
    
    @staticmethod
    def hash_password(password: str) -> str:
        """Hash password using SHA256"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def register_user(self, username: str, password: str, email: str) -> Tuple[bool, str]:
        """Register a new user"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            hashed_password = self.hash_password(password)
            
            cursor.execute('''
                INSERT INTO users (username, password, email, role, subscription_status)
                VALUES (?, ?, ?, ?, ?)
            ''', (username, hashed_password, email, "user", "free"))
            
            conn.commit()
            conn.close()
            return True, "User registered successfully!"
        except sqlite3.IntegrityError:
            return False, "Username or email already exists!"
        except Exception as e:
            return False, f"Registration failed: {str(e)}"
    
    def verify_user(self, username: str, password: str) -> Tuple[bool, Optional[int]]:
        """Verify user credentials and return user_id if valid"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            hashed_password = self.hash_password(password)
            
            cursor.execute('''
                SELECT id, is_active FROM users 
                WHERE username = ? AND password = ?
            ''', (username, hashed_password))
            
            result = cursor.fetchone()
            
            if result:
                user_id, is_active = result
                if is_active:
                    # Update last login
                    cursor.execute('''
                        UPDATE users SET last_login = CURRENT_TIMESTAMP
                        WHERE id = ?
                    ''', (user_id,))
                    conn.commit()
                    conn.close()
                    return True, user_id
                else:
                    conn.close()
                    return False, None
            
            conn.close()
            return False, None
        except Exception as e:
            print(f"Error verifying user: {str(e)}")
            return False, None
    
    def get_user_info(self, user_id: int) -> Optional[Dict]:
        """Get user information"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT id, username, email, role, created_at, last_login, is_active
                FROM users WHERE id = ?
            ''', (user_id,))
            
            result = cursor.fetchone()
            conn.close()
            
            if result:
                return {
                    "id": result[0],
                    "username": result[1],
                    "email": result[2],
                    "role": result[3],
                    "created_at": result[4],
                    "last_login": result[5],
                    "is_active": result[6]
                }
            return None
        except Exception as e:
            print(f"Error getting user info: {str(e)}")
            return None
    
    def log_activity(self, user_id: int, activity_type: str, description: str = "", 
                    image_count: int = 0, difficulty_level: str = "") -> bool:
        """Log user activity"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO activities 
                (user_id, activity_type, description, image_count, difficulty_level)
                VALUES (?, ?, ?, ?, ?)
            ''', (user_id, activity_type, description, image_count, difficulty_level))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error logging activity: {str(e)}")
            return False
    
    def get_all_users(self) -> List[Dict]:
        """Get all users (admin only)"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT id, username, email, role, created_at, last_login, is_active
                FROM users ORDER BY created_at DESC
            ''')
            
            results = cursor.fetchall()
            conn.close()
            
            users = []
            for row in results:
                users.append({
                    "id": row[0],
                    "username": row[1],
                    "email": row[2],
                    "role": row[3],
                    "created_at": str(row[4])[:10] if row[4] else None,
                    "last_login": str(row[5])[:10] if row[5] else "Never",
                    "is_active": bool(row[6])
                })
            
            return users
        except Exception as e:
            print(f"Error getting users: {str(e)}")
            return []
    
    def get_all_activities(self, user_id: Optional[int] = None) -> List[Dict]:
        """Get all activities or activities for specific user"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            if user_id:
                cursor.execute('''
                    SELECT a.id, a.user_id, u.username, a.activity_type, 
                           a.description, a.image_count, a.difficulty_level, 
                           a.timestamp, a.status
                    FROM activities a
                    JOIN users u ON a.user_id = u.id
                    WHERE a.user_id = ?
                    ORDER BY a.timestamp DESC
                    LIMIT 100
                ''', (user_id,))
            else:
                cursor.execute('''
                    SELECT a.id, a.user_id, u.username, a.activity_type, 
                           a.description, a.image_count, a.difficulty_level, 
                           a.timestamp, a.status
                    FROM activities a
                    JOIN users u ON a.user_id = u.id
                    ORDER BY a.timestamp DESC
                    LIMIT 100
                ''')
            
            results = cursor.fetchall()
            conn.close()
            
            activities = []
            for row in results:
                activities.append({
                    "id": row[0],
                    "user_id": row[1],
                    "username": row[2],
                    "activity_type": row[3],
                    "description": row[4],
                    "image_count": row[5],
                    "difficulty_level": row[6],
                    "timestamp": str(row[7]),
                    "status": row[8]
                })
            
            return activities
        except Exception as e:
            print(f"Error getting activities: {str(e)}")
            return []
    
    def toggle_user_status(self, user_id: int) -> bool:
        """Toggle user active status"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            cursor.execute('''
                UPDATE users SET is_active = CASE 
                    WHEN is_active = 1 THEN 0
                    ELSE 1
                END
                WHERE id = ?
            ''', (user_id,))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error toggling user status: {str(e)}")
            return False
    
    def get_user_stats(self) -> Dict:
        """Get overall statistics"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            # Total users
            cursor.execute('SELECT COUNT(*) FROM users')
            total_users = cursor.fetchone()[0]
            
            # Active users
            cursor.execute('SELECT COUNT(*) FROM users WHERE is_active = 1')
            active_users = cursor.fetchone()[0]
            
            # Total activities
            cursor.execute('SELECT COUNT(*) FROM activities')
            total_activities = cursor.fetchone()[0]
            
            # Activities by type
            cursor.execute('''
                SELECT activity_type, COUNT(*) as count
                FROM activities
                GROUP BY activity_type
            ''')
            activities_by_type = dict(cursor.fetchall())
            
            # Average images per session
            cursor.execute('''
                SELECT AVG(image_count) FROM activities
                WHERE image_count > 0
            ''')
            result = cursor.fetchone()
            avg_images = result[0] if result[0] else 0
            
            conn.close()
            
            return {
                "total_users": total_users,
                "active_users": active_users,
                "total_activities": total_activities,
                "activities_by_type": activities_by_type,
                "avg_images_per_session": round(float(avg_images), 2)
            }
        except Exception as e:
            print(f"Error getting stats: {str(e)}")
            return {}
    
    def increment_pictures_used(self, user_id: int, picture_count: int) -> bool:
        """Increment picture count for user"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            cursor.execute('''
                UPDATE users SET pictures_used = pictures_used + ?
                WHERE id = ?
            ''', (picture_count, user_id))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error incrementing pictures: {str(e)}")
            return False
    
    def get_pictures_used(self, user_id: int) -> int:
        """Get total pictures used by user"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            cursor.execute('SELECT pictures_used FROM users WHERE id = ?', (user_id,))
            result = cursor.fetchone()
            conn.close()
            
            return result[0] if result else 0
        except Exception as e:
            print(f"Error getting pictures used: {str(e)}")
            return 0
    
    def get_subscription_status(self, user_id: int) -> str:
        """Get user subscription status"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            cursor.execute('SELECT subscription_status FROM users WHERE id = ?', (user_id,))
            result = cursor.fetchone()
            conn.close()
            
            return result[0] if result else 'free'
        except Exception as e:
            print(f"Error getting subscription status: {str(e)}")
            return 'free'
    
    def upgrade_subscription(self, user_id: int, plan_type: str, transaction_id: str, amount: float) -> bool:
        """Upgrade user subscription after payment"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            # Update user subscription status
            cursor.execute('''
                UPDATE users SET subscription_status = ?
                WHERE id = ?
            ''', (plan_type, user_id))
            
            # Add subscription record
            payment_date = datetime.now().isoformat()
            expiry_date = (datetime.now() + timedelta(days=365)).isoformat() if plan_type == 'yearly' else (datetime.now() + timedelta(days=30)).isoformat()
            
            cursor.execute('''
                INSERT INTO subscriptions 
                (user_id, plan_type, payment_status, transaction_id, amount, payment_date, expiry_date)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (user_id, plan_type, 'completed', transaction_id, amount, payment_date, expiry_date))
            
            # Reset pictures_used for premium users
            if plan_type in ['premium_monthly', 'premium_yearly']:
                cursor.execute('UPDATE users SET pictures_used = 0 WHERE id = ?', (user_id,))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error upgrading subscription: {str(e)}")
            return False
    
    def get_payment_history(self, user_id: int) -> List[Dict]:
        """Get user payment history"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT id, plan_type, payment_status, amount, currency, payment_date, expiry_date
                FROM subscriptions
                WHERE user_id = ?
                ORDER BY payment_date DESC
            ''', (user_id,))
            
            results = cursor.fetchall()
            conn.close()
            
            payments = []
            for row in results:
                payments.append({
                    "id": row[0],
                    "plan_type": row[1],
                    "payment_status": row[2],
                    "amount": row[3],
                    "currency": row[4],
                    "payment_date": row[5],
                    "expiry_date": row[6]
                })
            
            return payments
        except Exception as e:
            print(f"Error getting payment history: {str(e)}")
            return []

@st.cache_resource
def get_database() -> DatabaseManager:
    """Get or create database instance with SQLite (cached by Streamlit)"""
    return DatabaseManager(db_name="app_database.db")
