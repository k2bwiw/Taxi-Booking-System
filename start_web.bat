@echo off
rem Double-click this file to start the Taxi Booking System website
cd /d "%~dp0"
echo Starting the website... keep this window open while you use it.
start "" http://127.0.0.1:5000
python web.py
pause
