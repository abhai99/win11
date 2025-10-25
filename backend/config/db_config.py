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