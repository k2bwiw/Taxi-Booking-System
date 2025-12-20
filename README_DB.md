# Taxi Bokking System - Database Setup

**Database Name:** start_system_db
**Database Type:** MariaDB (compatible with MySQL)
**Storage Engine** InnoDB

## How to connect
1. Open DataGrip or MySQL Workbench
2. Create connection:
-Host: localhost
-Port: 3306
-User: root
3. Test connection - "Succesful"
4. Set default schema to: 'start_system_db'
5. To recreate tables, run '/database/db_setup.sql'.
## Tables created
-Customer
-Driver
-Admin
-Bookings
-Car
-Payment

Each table uses 'ENGINE = InnoDB' and include foreign keys