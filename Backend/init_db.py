"""
Database initialization script for Medicine Tracker.
Run this script once to create all required database tables.
"""

import mysql.connector
from mysql.connector import Error
from app import app, db
import sys

from mysql_config import MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD, MYSQL_PORT

# MySQL connection parameters (loaded from mysql_config.py)
MYSQL_CONFIG = {
    'host': MYSQL_HOST,
    'user': MYSQL_USER,
    'password': MYSQL_PASSWORD,
    'port': MYSQL_PORT
}

DATABASE_NAME = 'medicine_tracker'

def create_database():
    """Create the medicine_tracker database if it doesn't exist."""
    try:
        conn = mysql.connector.connect(**MYSQL_CONFIG)
        cursor = conn.cursor()
        
        # Create database
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DATABASE_NAME}")
        print(f"✓ Database '{DATABASE_NAME}' created or already exists.")
        
        cursor.close()
        conn.close()
    except Error as err:
        if err.errno == 1045:
            print(f"\n✗ Access denied! MySQL authentication failed.")
            print(f"   User: {MYSQL_CONFIG['user']}")
            print(f"   Host: {MYSQL_CONFIG['host']}:{MYSQL_CONFIG['port']}")
            print(f"\n   To fix this:")
            print(f"   1. Edit this file (init_db.py)")
            print("   2. Update MYSQL_CONFIG with your credentials:")
            print("      Example:")
            print("      MYSQL_CONFIG = {")
            print("          'host': 'localhost',")
            print("          'user': 'root',")
            print("          'password': 'YOUR_PASSWORD',  # Add your password here")
            print("          'port': 3306")
            print("      }")
            return False
        elif err.errno == 2003:
            print(f"\n✗ Cannot connect to MySQL server!")
            print(f"   Make sure MySQL is running on {MYSQL_CONFIG['host']}:{MYSQL_CONFIG['port']}")
            print(f"   You can start MySQL from Services (Win+R > services.msc)")
            return False
        else:
            print(f"✗ Error creating database: {err}")
            return False
    
    return True

def create_tables():
    """Create all required tables in the database."""
    try:
        with app.app_context():
            db.create_all()
            print("✓ All tables created successfully.")
            return True
    except Exception as err:
        print(f"✗ Error creating tables: {err}")
        return False

if __name__ == '__main__':
    print("=" * 50)
    print("Medicine Tracker - Database Initialization")
    print("=" * 50)
    print(f"\nMySQL Configuration:")
    print(f"  Host: {MYSQL_CONFIG['host']}:{MYSQL_CONFIG['port']}")
    print(f"  User: {MYSQL_CONFIG['user']}")
    
    print("\nStep 1: Creating database...")
    if not create_database():
        sys.exit(1)
    
    print("\nStep 2: Creating tables...")
    if not create_tables():
        sys.exit(1)
    
    print("\n" + "=" * 50)
    print("Database initialization completed successfully!")
    print("=" * 50)
