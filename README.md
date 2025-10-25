# WinGo Data Tracker - Python/PHP Version

This is a web application that fetches data from the WinGo API, processes it, and stores it in a MySQL database. The application has both a Python backend and a PHP frontend.

## Project Structure

```
win199/
├── backend/
│   ├── app.py              # Main Flask application
│   ├── database.py         # Database operations
│   ├── models.py           # Data models
│   ├── requirements.txt    # Python dependencies
│   ├── .env               # Environment variables
│   ├── config/
│   │   └── db_config.py   # Database configuration
│   └── scheduler/
│       └── auto_fetch.py  # Automated data fetching
├── frontend/
│   ├── index.php           # Main page
│   ├── style.css           # Styling
│   ├── script.js           # Frontend logic
│   ├── config/
│   │   └── db_config.php  # Database configuration
│   ├── api/
│   │   ├── fetch_data.php  # Fetch data from WinGo API
│   │   ├── get_records.php # Get records for a date
│   │   └── get_dates.php   # Get all available dates
│   └── templates/
└── README.md
```

## Features

1. **Automatic Data Fetching**: Fetches data from WinGo API every minute at 02 seconds
2. **Data Processing**: Processes date, time, day information in IST
3. **Classification**: Determines "Big" (5-9) or "Small" (0-4) based on number
4. **Color Coding**: Assigns colors based on the number
5. **Database Storage**: Stores data with auto-incrementing serial numbers in MySQL
6. **Pagination**: Displays data in a table with pagination (one day per page)
7. **Persistent Storage**: Data persists even when the website is closed

## Setup Instructions

### Backend (Python)

1. Install Python dependencies:
   ```
   pip install -r backend/requirements.txt
   ```

2. Configure database settings in `backend/.env`:
   ```
   DB_HOST=srv1676.hstgr.io
   DB_USER=u812857584_win99
   DB_PASSWORD=Wingo99@
   DB_NAME=u812857584_win99
   DB_PORT=3306
   ```

3. Run the Flask application:
   ```
   python backend/app.py
   ```

4. Run the scheduler for automatic data fetching:
   ```
   python backend/scheduler/auto_fetch.py
   ```

### Frontend (PHP)

1. Upload the `frontend` directory files to your web server
2. Configure database settings in `frontend/config/db_config.php`
3. Ensure your web server supports PHP and can connect to the MySQL database

## API Endpoints

### Python Backend (Flask)
- `GET /` - Home endpoint
- `GET /api/fetch-data` - Fetch data from WinGo API
- `POST /api/save-record` - Save a record to the database
- `GET /api/records/<date>` - Get records for a specific date
- `GET /api/dates` - Get all available dates

### PHP Frontend APIs
- `api/fetch_data.php` - Fetch and save data from WinGo API
- `api/get_records.php?date=YYYY-MM-DD` - Get records for a specific date
- `api/get_dates.php` - Get all available dates

## Database Schema

The application uses a MySQL database with the following table structure:

```sql
CREATE TABLE wingo_records (
    id INT AUTO_INCREMENT PRIMARY KEY,
    date DATE NOT NULL,
    day VARCHAR(10) NOT NULL,
    time TIME NOT NULL,
    issue_number VARCHAR(20) NOT NULL,
    number INT NOT NULL,
    big_small VARCHAR(10) NOT NULL,
    colour VARCHAR(10) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## Deployment

For Hostinger shared hosting:
1. Upload the frontend files to your public_html directory
2. Configure the database connection in `config/db_config.php`
3. Set up cron jobs to run the data fetching script periodically

## Requirements

- Python 3.6+
- Flask
- MySQL database
- PHP 7.0+
- Web server (Apache/Nginx)