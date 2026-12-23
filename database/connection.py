import os
import socket
import subprocess
import time
import mysql.connector

# Database login details - change them here only, every other file uses this
DB_CONFIG = {
    "host": "localhost",
    "port": 3306,
    "user": "root",
    "password": "",
    "database": "start_system_db",
}

# Where XAMPP is installed
XAMPP_MYSQL = r"C:\xampp\mysql\bin\mysqld.exe"
XAMPP_MY_INI = r"C:\xampp\mysql\bin\my.ini"

def get_connection():
    return mysql.connector.connect(**DB_CONFIG)

# True if something is listening on the MySQL port
def is_database_running():
    try:
        with socket.create_connection((DB_CONFIG["host"], DB_CONFIG["port"]), timeout=1):
            return True
    except OSError:
        return False

# Start XAMPP's MySQL in the background if it is not running yet
def start_database():
    if is_database_running():
        return True
    if not os.path.exists(XAMPP_MYSQL):
        print("MySQL is not running and XAMPP was not found. Start MySQL manually.")
        return False

    print("Starting the database...")
    subprocess.Popen(
        [XAMPP_MYSQL, f"--defaults-file={XAMPP_MY_INI}", "--standalone"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        # keeps MySQL running after the app closes, without a console window
        creationflags=subprocess.DETACHED_PROCESS | subprocess.CREATE_NO_WINDOW,
    )
    for _ in range(20): # wait up to 10 seconds
        if is_database_running():
            print("Database started.")
            return True
        time.sleep(0.5)
    print("The database did not start. Try starting MySQL in the XAMPP Control Panel.")
    return False

# Run this file on its own to test the connection
def connect_database():
    try:
        connection = get_connection()
        if connection.is_connected():
            print("Connection to the database successful")
            return connection
    except mysql.connector.Error as err:
        print(f"Error: {err}")

if __name__ == "__main__":
    connect_database()
