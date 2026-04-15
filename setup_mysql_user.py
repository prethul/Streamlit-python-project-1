#!/usr/bin/env python
"""Create MySQL user for the app or reset access"""

import mysql.connector
from mysql.connector import Error
import subprocess
import sys

def get_mysql_connection_as_root():
    """Try to connect as root with various methods"""
    
    # First try: use mysql command line with socket
    try:
        result = subprocess.run(
            [
                r"C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe",
                "-u", "root",
                "--protocol=TCP",
                "-e", "SELECT 1"
            ],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0:
            print("✅ Can connect to MySQL as root (no password)")
            return True
    except Exception as e:
        print(f"Cannot connect via mysql CLI: {e}")
    
    # Try with common passwords
    passwords = ["", "root", "123456", "password", "mysql", ""]
    
    for password in passwords:
        try:
            conn = mysql.connector.connect(
                host="localhost",
                user="root", 
                password=password,
                port=3306
            )
            print(f"✅ Successfully connected with password: '{password}'")
            return conn
        except Error:
            continue
    
    return None

def setup_app_user():
    """Create an app user without password requirement"""
    print("Setting up MySQL for the app...")
    
    # Try to get connection
    try:
        result = subprocess.run(
            [
                r"C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe",
                "-u", "root",
                "--protocol=TCP",
                "-e", """
                    GRANT ALL PRIVILEGES ON note_generator.* TO 'appuser'@'localhost' IDENTIFIED BY '';
                    FLUSH PRIVILEGES;
                """
            ],
            capture_output=True,
            text=True,
            timeout=10
        )
        
        if result.returncode == 0:
            print("✅ Created appuser without password")
            return True
        else:
            print(f"Error: {result.stderr}")
            
            # Try alternative: create user with python-mysql
            try:
                conn = mysql.connector.connect(
                    host="localhost",
                    user="root",
                    port=3306
                )
                cursor = conn.cursor()
                cursor.execute("CREATE DATABASE IF NOT EXISTS note_generator")
                cursor.execute("DROP USER IF EXISTS 'appuser'@'localhost'")
                cursor.execute("CREATE USER 'appuser'@'localhost'")
                cursor.execute("GRANT ALL PRIVILEGES ON note_generator.* TO 'appuser'@'localhost'")
                cursor.execute("FLUSH PRIVILEGES")
                cursor.close()
                conn.close()
                print("✅ Created appuser without password")
                return True
            except Exception as e:
                print(f"Cannot create user: {e}")
                return False
    
    except Exception as e:
        print(f"Error: {e}")
        return False

if __name__ == "__main__":
    if setup_app_user():
        print("\n✅ Setup complete! Use these credentials in database.py:")
        print("  user='appuser'")
        print("  password=''")
        sys.exit(0)
    else:
        print("\n❌ Could not set up MySQL user")
        print("Manual setup required:")
        print("1. Open MySQL with: mysql -u root")
        print("2. Run: CREATE USER 'appuser'@'localhost' IDENTIFIED BY '';")
        print("3. Run: GRANT ALL PRIVILEGES ON note_generator.* TO 'appuser'@'localhost';")
        print("4. Run: FLUSH PRIVILEGES;")
        sys.exit(1)
