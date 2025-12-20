import mysql.connector
 
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="start_system_db"
        )

# Create driver
def create_driver(name, email, gender, status, vehicle_number, password):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            INSERT INTO DRIVER (name, email, gender, status, vehicle_number, password) 
            VALUES (%s, %s, %s, %s, %s, %s)
            """, 
            (name, email, gender, status, vehicle_number, password)

        )
        conn.commit()
        return cur.lastrowid
    except Exception as e:
        print("There is a error creating driver:", e)
        return None
    finally:
        cur.close()
        conn.close()

# Get driver by email
def get_driver_by_email(email):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT driver_id, name, email, gender, status, vehicle_number, password
            FROM DRIVER
            WHERE email = %s
            """,
            (email,)
        )
        return cur.fetchone()
    except Exception as e:
        print("Error getting driver by email:", e)
        return None 
    finally:
        cur.close()
        conn.close()

# Get driver by ID
def get_driver_by_id(driver_id):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT driver_id, name, email, gender, status, vehicle_number, password
             FROM DRIVER
              WHERE driver_id = %s
                """,
                (driver_id,)
        )
        return cur.fetchone()
    except Exception as e:
        print("Error getting driver by ID:", e)
        return None
    finally:
        cur.close()
        conn.close()

# Get driver by gender
def get_driver_by_gender(gender):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT driver_id, name, gender
             FROM DRIVER
              WHERE gender = %s
                """,
                (gender,)
        )
        return cur.fetchone()
    except Exception as e:
        print("Error getting driver by gender:", e)
        return None
    finally:
        cur.close()
        conn.close()

# Get all drivers

def get_all_drivers():
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT driver_id, 
            name,
            email,
            gender,
            status,
            vehicle_number
            FROM driver
            """,
            
        )
        return cur.fetchall()
    except Exception as e:
        print("Error showing all drivers:", e)
        return[]
    finally:
        cur.close()
        conn.close()

# Update driver

def update_driver(driver_id, name=None, email=None, gender=None, status=None, vehicle_number=None, password=None):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
          """
            UPDATE DRIVER
            SET name = %s,
            email=%s,
            gender=%s,
            status=%s,
            vehicle_number=%s,
            password=%s
            WHERE driver_id=%s
        """,
        (driver_id, name, email, gender, status, vehicle_number, password)
    )
      
        conn.commit()
        return cur.rowcount
    
    except Exception as e:
        print("Error updating driver:", e)
        return None
    finally:
        cur.close()
        conn.close()

# Delete driver

def delete_driver(driver_id):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            DELETE FROM DRIVER
             WHERE driver_id = %s
             """,
            (driver_id,)
        )
        conn.commit()

        return cur.rowcount
    except Exception as e:
        print("Error deleting a driver:", e)
        return None
    finally:
        cur.close()
        conn.close()