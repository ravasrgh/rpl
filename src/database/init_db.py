"""
Database Initialization Script
Run this once to create database and tables
"""
import os
from database.db_manager import db_manager
from config import settings


def init_database():
    """
    Initialize database with schema
    This will create all tables if they don't exist
    """
    print("=" * 50)
    print("Initializing Healthy Buddy Database...")
    print("=" * 50)
    
    # Database already initialized in db_manager
    # But we can add additional setup here if needed
    
    # Check if database file exists
    if os.path.exists(settings.DATABASE_PATH):
        print(f"Database found at: {settings.DATABASE_PATH}")
    else:
        print(f"Database will be created at: {settings.DATABASE_PATH}")
    
    # Connection will auto-create tables via schema.sql
    conn = db_manager.get_connection()
    
    # Verify tables exist
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = cursor.fetchall()
    
    print("\nTables created:")
    for table in tables:
        print(f"  - {table[0]}")
    
    print("\nDatabase initialization complete!")
    return True


def reset_database():
    """
    Reset database (DELETE ALL DATA!)
    Use with caution - only for development
    """
    import sqlite3
    
    print("WARNING: This will delete all data!")
    confirm = input("Type 'YES' to confirm: ")
    
    if confirm != 'YES':
        print("Database reset cancelled")
        return False
    
    # Close existing connections
    db_manager.close()
    
    # Delete database file
    if os.path.exists(settings.DATABASE_PATH):
        os.remove(settings.DATABASE_PATH)
        print("Old database deleted")
    
    # Reinitialize
    init_database()
    print("Database reset complete!")
    return True


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == '--reset':
        reset_database()
    else:
        init_database()