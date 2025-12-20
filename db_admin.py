import mysql.connector
 
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="start_system_db"
        )


# Create admin
def create_admin(name, email, password):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            INSERT INTO ADMIN (name, email, password) 
            VALUES (%s, %s, %s)
            """, 
            (name, email, password)

        )
        conn.commit()
        return cur.lastrowid
    except Exception as e:
        print("There is a error inserting admin:", e)
        return None
    finally:
        cur.close()
        conn.close()

# Get admin by email/ id
def get_admin_by_email(email):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT admin_id, name, email, password
            FROM ADMIN
            WHERE email = %s
            """,
            (email,)
        )
        return cur.fetchone()
    except Exception as e:
        print("Error getting admin by email:", e)
        return None 
    finally:
        cur.close()
        conn.close()

def get_admin_by_id(admin_id):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT admin_id, name, email, password
             FROM ADMIN
              WHERE admin_id = %s
                """,
                (admin_id,)
        )
        return cur.fetchone()
    except Exception as e:
        print("Error getting admin by id:", e)
        return None
    finally:
        cur.close()
        conn.close()

# Update admin
def update_admin(admin_id, name, email, password):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
          """
        UPDATE ADMIN
        SET name = %s,
            email=%s,
            password=%s
        WHERE admin_id = %s
        """,
        (name, email, password, admin_id)
    )
      
        conn.commit()
        return cur.rowcount
    
    except Exception as e:
        print("Error updating admin:", e)
        return None
    finally:
        cur.close()
        conn.close()

# Delete admin
def delete_admin(admin_id):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """DELETE FROM ADMIN
             WHERE admin_id = %s"
             """,
            (admin_id,)
        )
        conn.commit()

        return cur.rowcount
    except Exception as e:
        print("Error deleting admin:", e)
        return None
    finally:
        cur.close()
        conn.close()