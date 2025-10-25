import mysql.connector
from config.db_config import DB_CONFIG
from datetime import datetime

def get_db_connection():
    """Create and return a database connection"""
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection
    except mysql.connector.Error as err:
        print(f"Error connecting to database: {err}")
        return None

def init_database():
    """Initialize the database tables if they don't exist"""
    connection = get_db_connection()
    if connection is None:
        return False
    
    cursor = connection.cursor()
    
    # Create the records table
    create_table_query = """
    CREATE TABLE IF NOT EXISTS wingo_records (
        id INT AUTO_INCREMENT PRIMARY KEY,
        date DATE NOT NULL,
        day VARCHAR(10) NOT NULL,
        time TIME NOT NULL,
        issue_number VARCHAR(20) NOT NULL,
        number INT NOT NULL,
        big_small VARCHAR(10) NOT NULL,
        colour VARCHAR(10) NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """
    
    try:
        cursor.execute(create_table_query)
        connection.commit()
        cursor.close()
        connection.close()
        return True
    except mysql.connector.Error as err:
        print(f"Error creating table: {err}")
        cursor.close()
        connection.close()
        return False

def insert_record(date, day, time, issue_number, number, big_small, colour):
    """Insert a new record into the database"""
    connection = get_db_connection()
    if connection is None:
        return False
    
    cursor = connection.cursor()
    
    insert_query = """
    INSERT INTO wingo_records (date, day, time, issue_number, number, big_small, colour)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """
    
    try:
        cursor.execute(insert_query, (date, day, time, issue_number, number, big_small, colour))
        connection.commit()
        cursor.close()
        connection.close()
        return True
    except mysql.connector.Error as err:
        print(f"Error inserting record: {err}")
        cursor.close()
        connection.close()
        return False

def get_records_for_date(date):
    """Retrieve all records for a specific date"""
    connection = get_db_connection()
    if connection is None:
        return []
    
    cursor = connection.cursor(dictionary=True)
    
    select_query = """
    SELECT id, date, day, time, issue_number, number, big_small, colour
    FROM wingo_records
    WHERE date = %s
    ORDER BY time DESC
    """
    
    try:
        cursor.execute(select_query, (date,))
        records = cursor.fetchall()
        cursor.close()
        connection.close()
        return records
    except mysql.connector.Error as err:
        print(f"Error retrieving records: {err}")
        cursor.close()
        connection.close()
        return []

def get_all_dates():
    """Retrieve all unique dates from the database"""
    connection = get_db_connection()
    if connection is None:
        return []
    
    cursor = connection.cursor()
    
    select_query = """
    SELECT DISTINCT date
    FROM wingo_records
    ORDER BY date DESC
    """
    
    try:
        cursor.execute(select_query)
        dates = [row[0] for row in cursor.fetchall()]
        cursor.close()
        connection.close()
        return dates
    except mysql.connector.Error as err:
        print(f"Error retrieving dates: {err}")
        cursor.close()
        connection.close()
        return []