# Add a new customer
import mysql.connector
 
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="start_system_db"
        )

def create_customer(name, email, phone, password):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            INSERT INTO CUSTOMER (name, email,phone, password) 
            VALUES (%s, %s, %s, %s)
            """, 
            (name, email, phone, password)

        )
        conn.commit()
        return cur.lastrowid
    except Exception as e:
        print("There is a error inserting a customer:", e)
        return None
    finally:
        cur.close()
        conn.close()


# Get customer by email/ id
def get_customer_by_email(email):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT customer_id, name, email, phone, password
            FROM CUSTOMER
            WHERE email = %s
            """,
            (email,)
        )
        return cur.fetchone()
    except Exception as e:
        print("Error fetching customer", e)
        return None 
    finally:
        cur.close()
        conn.close()

def get_customer_by_id(customer_id):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT customer_id, name, email, phone, password
             FROM customer
              WHERE customer_id = %s
                """,
                (customer_id,)
        )
        return cur.fetchone()
    except Exception as e:
        print("Error:", e)
        return None
    finally:
        cur.close()
        conn.close()

# Get all customer (for admin)
def get_all_customers():
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT customer_id, 
            name,
            email,
            phone,
            password
            FROM CUSTOMER
            """,
            
        )
        return cur.fetchall()
    except Exception as e:
        print("Error showing all customers:", e)
        return[]
    finally:
        cur.close()
        conn.close()


# Update the customer table
def update_customer(customer_id, name, email, phone, password):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
          """
        UPDATE CUSTOMER
        SET name = %s,
            email=%s,
            phone=%s,
            password=%s
        WHERE customer_id = %s
        """,
        (name, email, phone, password, customer_id)
    )
      
        conn.commit()
        return cur.rowcount
    
    except Exception as e:
        print("Error updating customer:", e)
        return None
    finally:
        cur.close()
        conn.close()

# Delete customer
def delete_customer(customer_id):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            DELETE FROM CUSTOMER
             WHERE customer_id = %s
             """,
            (customer_id,)
        )
        conn.commit()

        return cur.rowcount
    except Exception as e:
        print("Error deleting a customer:", e)
        return None
    finally:
        cur.close()
        conn.close()