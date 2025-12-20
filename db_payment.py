import mysql.connector
 
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="start_system_db"
        )

# Create payment
def create_payment(booking_id, method, status, fare):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            INSERT INTO PAYMENT(
            booking_id,
            method,
            status,
            fare
            )
            VALUES(%s,%s,%s,%s)
            """,
            (
                booking_id,
                method,
                status,
                fare)
            )
        conn.commit()
        return cur.lastrowid
    except Exception as e:
        print("There is a error creating a payment:", e)
        return None
    finally:
        cur.close()
        conn.close()

# Get payment by ID
def get_payment_by_id(payment_id):
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute(
            """
            SELECT payment_id, 
            booking_id,
            fare,
            method, 
            status
            FROM PAYMENT
            WHERE payment_id = %s
            """,
        (payment_id,)
        )
        return cur.fetchone()
    except Exception as e:
        print("Error showing payment based on ID:", e)
        return None
    finally:
        cur.close()
        conn.close()

# Get payment by Booking ID

def get_payment_by_booking(booking_id):
    conn = get_connection()
    cur = conn.cursor(buffered=True)

    try:
        cur.execute(
            """
            SELECT booking_id, 
            payment_id,
            method,
            status,
            fare
            FROM PAYMENT
            WHERE booking_id = %s
            """,
            (booking_id,)
        )
        payment = cur.fetchone()
        return payment
    except Exception as e:
        print("Error showing payment based on Booking ID:", e)
        return None
    finally:
        cur.close()
        conn.close()

# Show all payments
def get_all_payments():
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT payment_id, 
            booking_id,
            method,
            fare,
            status
            FROM PAYMENT
            ORDER BY booking_id DESC
            """,
            
        )
        return cur.fetchall()
    except Exception as e:
        print("Error showing all payments:", e)
        return[]
    finally:
        cur.close()
        conn.close()

# Update payment status

def update_payment_status(payment_id, new_status):
    """
    UPDATE the status of a payment (pending -> completed).
    """
    
    conn = get_connection()
    cur = conn.cursor()

    try:
        sql = "UPDATE payment SET status = %s WHERE payment_id = %s"
        params = (new_status, payment_id)
        cur.execute(sql,params)
        conn.commit()
        return cur.rowcount
    except Exception as e:
        print("Error updating payment status:", e)
        return None
    finally:
        cur.close()
        conn.close()

# Delete payment

def delete_payment(payment_id):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            DELETE FROM PAYMENT
            WHERE payment_id = %s
            """,
            (payment_id,)
        )
        conn.commit()
        return cur.rowcount
    except Exception as e:
        print("Error deleting a payment:", e)
        return None
    finally:
        cur.close()
        conn.close()
