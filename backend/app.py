from flask import Flask, jsonify, request
from flask_cors import CORS
import requests
import json
from datetime import datetime
import pytz
from database import init_database, insert_record, get_records_for_date, get_all_dates
from models import APIResponse
from typing import Dict, Any

app = Flask(__name__)
CORS(app)

# Initialize database
init_database()

@app.route('/')
def home():
    """Home endpoint"""
    return jsonify({"message": "Wingo Data API is running"})

@app.route('/api/fetch-data', methods=['GET'])
def fetch_data():
    """Fetch data from the WinGo API"""
    try:
        # Make request to the WinGo API
        url = "https://draw.ar-lottery01.com/WinGo/WinGo_1M/GetHistoryIssuePage.json"
        response = requests.get(url)
        
        if response.status_code == 200:
            data = response.json()
            return jsonify(data)
        else:
            return jsonify({"error": "Failed to fetch data from API"}), 500
            
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/save-record', methods=['POST'])
def save_record():
    """Save a record to the database"""
    try:
        data: Dict[str, Any] = request.json or {}
        
        # Extract data from the API response
        issue_number = data.get('issueNumber', '')
        number = int(data.get('number', 0))
        
        # Process date and time in IST
        ist = pytz.timezone('Asia/Kolkata')
        now = datetime.now(ist)
        
        date = now.strftime('%Y-%m-%d')
        day = now.strftime('%A')
        time = now.strftime('%I:%M:%S %p')
        
        # Determine Big/Small
        big_small = 'Big' if number >= 5 else 'Small'
        
        # Determine color
        colour_map = {
            0: 'red', 1: 'red', 2: 'red', 3: 'green', 4: 'green',
            5: 'green', 6: 'red', 7: 'red', 8: 'green', 9: 'green'
        }
        colour = colour_map.get(number, 'unknown')
        
        # Save to database
        success = insert_record(date, day, time, issue_number, number, big_small, colour)
        
        if success:
            return jsonify({"message": "Record saved successfully"}), 200
        else:
            return jsonify({"error": "Failed to save record"}), 500
            
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/records/<date>', methods=['GET'])
def get_records(date):
    """Get records for a specific date"""
    try:
        records = get_records_for_date(date)
        return jsonify(records), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/dates', methods=['GET'])
def get_dates():
    """Get all available dates"""
    try:
        dates = get_all_dates()
        return jsonify(dates), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)