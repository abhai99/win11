"""
Database connection test script for the Python backend
"""
import mysql.connector
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Database configuration
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'srv1676.hstgr.io'),
    'user': os.getenv('DB_USER', 'u812857584_win99'),
    'password': os.getenv('DB_PASSWORD', 'Wingo99@'),
    'database': os.getenv('DB_NAME', 'u812857584_win99'),
    'port': int(os.getenv('DB_PORT', 3306))
}

def test_db_connection():
    """Test the database connection"""
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        print("Database connection successful!")
        connection.close()
        return True
    except mysql.connector.Error as err:
        print(f"Error connecting to database: {err}")
        return False

if __name__ == "__main__":
    print("Testing database connection...")
    test_db_connection()