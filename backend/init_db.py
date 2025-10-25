"""
Database initialization script for the Python backend
Run this script once to create the required table
"""
from database import init_database

if __name__ == "__main__":
    success = init_database()
    if success:
        print("Database initialized successfully!")
    else:
        print("Failed to initialize database.")