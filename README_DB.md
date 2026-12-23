# Taxi Booking System - Database Setup

**Database Name:** start_system_db
**Database Type:** MariaDB (XAMPP, compatible with MySQL)

## Login details (XAMPP default)
- Host: localhost
- Port: 3306
- User: root
- Password: *(blank)*

These are set in one place: `database/connection.py`.

## Where to see the database
1. Open **XAMPP Control Panel** and click **Start** next to **Apache** and **MySQL**
2. Go to http://localhost/phpmyadmin
3. Click **start_system_db** on the left, then a table (admin, customer, driver, car, booking, payment)

## Passwords
Passwords are stored **hashed** (scrambled, can't be read back), not as plain text.
To give someone a new password, reset it from the app - you can't look it up in the database.
Old databases with plain text passwords can be converted once with:
`python -m database.hash_existing_passwords`

## How to run the app
The app starts XAMPP's MySQL by itself if it isn't running.

- **Website:** double-click `start_web.bat` (or run `python web.py`) and open http://127.0.0.1:5000
- **Python menu:** double-click `start.bat` (or run `python main.py`)

First time only: create the database and tables by importing
`database/db_setup.sql` in phpMyAdmin (http://localhost/phpmyadmin → Import),
or run: `mysql -u root < database/db_setup.sql`

Test the connection: `python -m database.connection`

Admin accounts can only be created from the Python menu (Admin panel → Sign up).

## Project structure
- `web.py` - website (Flask), pages are in `templates/`, styling in `static/style.css`
- `main.py` - main menu
- `modules/` - customer, driver, admin and booking screens
- `database/` - database connection and functions for each table
- `database/db_setup.sql` - creates the database and tables

## Tables
- admin
- customer
- driver
- car
- booking
- payment
