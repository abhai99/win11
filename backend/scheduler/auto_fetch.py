import requests
import json
import time
import schedule
from datetime import datetime
import pytz
import sys
import os

# Add the parent directory to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database import insert_record

def fetch_and_save_data():
    """Fetch data from WinGo API and save to database"""
    try:
        # Make request to the WinGo API
        url = "https://draw.ar-lottery01.com/WinGo/WinGo_1M/GetHistoryIssuePage.json"
        response = requests.get(url)
        
        if response.status_code == 200:
            data = response.json()
            
            # Get the latest record (first in the list)
            if data.get('data') and len(data['data']) > 0:
                latest_record = data['data'][0]
                
                # Extract data
                issue_number = latest_record.get('issueNumber', '')
                number = int(latest_record.get('number', 0))
                
                # Process date and time in IST
                ist = pytz.timezone('Asia/Kolkata')
                now = datetime.now(ist)
                
                date = now.strftime('%Y-%m-%d')
                day = now.strftime('%A')
                time_str = now.strftime('%I:%M:%S %p')
                
                # Determine Big/Small
                big_small = 'Big' if number >= 5 else 'Small'
                
                # Determine color
                colour_map = {
                    0: 'red', 1: 'red', 2: 'red', 3: 'green', 4: 'green',
                    5: 'green', 6: 'red', 7: 'red', 8: 'green', 9: 'green'
                }
                colour = colour_map.get(number, 'unknown')
                
                # Save to database
                success = insert_record(date, day, time_str, issue_number, number, big_small, colour)
                
                if success:
                    print(f"Record saved successfully: {issue_number} - {number} - {big_small} - {colour}")
                else:
                    print("Failed to save record")
            else:
                print("No data received from API")
        else:
            print(f"Failed to fetch data from API. Status code: {response.status_code}")
            
    except Exception as e:
        print(f"Error fetching and saving data: {str(e)}")

def schedule_jobs():
    """Schedule the data fetching job"""
    # Schedule the job to run every minute at 02 seconds
    schedule.every().minute.at(":02").do(fetch_and_save_data)
    
    print("Scheduler started. Waiting for scheduled time...")
    
    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    schedule_jobs()