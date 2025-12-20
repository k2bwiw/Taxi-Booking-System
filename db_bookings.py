import mysql.connector
from datetime import datetime

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="start_system_db"
        )

# Add new booking
def create_booking(customer_id, driver_id, pickup_location, dropoff_location, gender_preference="any", booking_time=None, status="pending"):
    if booking_time is None:
        booking_time = datetime.now()
    
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            INSERT INTO BOOKING (
            customer_id, 
            driver_id, 
            pickup_location, 
            dropoff_location, 
            gender_preference, 
            booking_time, 
            status
            ) 
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, 
            (
                customer_id, 
                driver_id, 
                pickup_location, 
                dropoff_location, 
                gender_preference, 
                booking_time, 
                status,
                )

        )
        conn.commit()
        return cur.lastrowid
    except Exception as e:
        print("There is a error creating a booking:", e)
        return None
    finally:
        cur.close()
        conn.close()

# Get booking by ID
def get_booking_by_id(booking_id):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT booking_id,
            customer_id, 
            driver_id, 
            pickup_location,
            dropoff_location, 
            gender_preference, 
            booking_time, 
            status
            FROM BOOKING
            WHERE booking_id = %s
            """,
        (booking_id,)
        )
        return cur.fetchone()
    except Exception as e:
        print("Error showing booking based on ID:", e)
        return None
    finally:
        cur.close()
        conn.close()

# Get booking by Customer ID
def get_booking_by_customer(customer_id):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT booking_id,
            customer_id, 
            driver_id, 
            pickup_location, 
            dropoff_location, 
            gender_preference, 
            booking_time, 
            status
            FROM BOOKING
            WHERE customer_id = %s
            ORDER BY booking_time DESC
            """,
            (customer_id,)
        )
        return cur.fetchall()

    except Exception as e:
        print("Error showing booking based on Customer ID:", e)
        return[]
    finally:
        cur.close()
        conn.close()

# Get booking by Driver ID
def get_booking_by_driver(driver_id):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT customer_id, 
            driver_id, 
            pickup_location, 
            dropoff_location, 
            gender_preference, 
            booking_time, 
            status
            FROM BOOKING
            WHERE driver_id = %s
            """,
            (driver_id,)
        )
        return cur.fetchall()
    except Exception as e:
        print("Error showing booking based on Driver ID:", e)
        return[]
    finally:
        cur.close()
        conn.close()

# Show all bookings
def get_all_bookings():
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT customer_id, 
            driver_id, 
            pickup_location, 
            dropoff_location, 
            gender_preference, 
            booking_time, 
            status
            FROM BOOKING
            ORDER BY booking_time DESC
            """,
            
        )
        return cur.fetchall()
    except Exception as e:
        print("Error showing all bookings:", e)
        return[]
    finally:
        cur.close()
        conn.close()

# Update bookings
def update_booking_status(booking_id, new_status):
    """
    UPDATE the status of a booking (pending -> completed).
    """
    
    conn = get_connection()
    cur = conn.cursor()

    try:
        sql = "UPDATE booking SET status = %s WHERE booking_id = %s"
        params = (new_status, booking_id)
        cur.execute(sql,params)
        conn.commit()
        return cur.rowcount
    except Exception as e:
        print("Error updating booking status:", e)
        return None
    finally:
        cur.close()
        conn.close()

# Delete booking
def delete_booking(booking_id):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            DELETE FROM BOOKING
            WHERE booking_id = %s
            """,
            (booking_id,)
        )
        conn.commit()
        return cur.rowcount
    except Exception as e:
        print("Error deleting a booking:", e)
        return None
    finally:
        cur.close()
        conn.close()
