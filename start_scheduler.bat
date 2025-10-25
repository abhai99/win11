@echo off
echo Starting data scheduler...
cd backend
python scheduler/auto_fetch.py
pause