import mysql.connector
 
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="start_system_db"
        )

# Create car
def create_car(name, driver_id, color, plate):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            INSERT INTO CAR (name, driver_id, color, plate) 
            VALUES (%s, %s, %s, %s)
            """, 
            (name, driver_id, color, plate)

        )
        conn.commit()
        return cur.lastrowid
    except Exception as e:
        print("There is a error creating car:", e)
        return None
    finally:
        cur.close()
        conn.close()

# Get car by ID
def get_car_by_id(car_id):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT car_id, name, driver_id, color, plate
             FROM CAR
              WHERE car_id = %s
                """,
                (car_id,)
        )
        return cur.fetchone()
    except Exception as e:
        print("Error getting car by ID:", e)
        return None
    finally:
        cur.close()
        conn.close()

# Get car by Driver ID

def get_car_by_driver(driver_id):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT car_id, name, color, plate
             FROM CAR
              WHERE driver_id = %s
                """,
                (driver_id,)
        )
        return cur.fetchone()
    except Exception as e:
        print("Error getting car by Driver ID:", e)
        return None
    finally:
        cur.close()
        conn.close()

# Get car by plate
def get_car_by_plate(plate):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT car_id, name, driver_id, color, plate
             FROM CAR
              WHERE plate = %s
                """,
                (plate,)
        )
        return cur.fetchone()
    except Exception as e:
        print("Error getting car by plate:", e)
        return None
    finally:
        cur.close()
        conn.close()
# GET all cars
def get_all_cars():
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT car_id, name, driver_id, color, plate
            FROM car
            """,
            
        )
        return cur.fetchall()
    except Exception as e:
        print("Error showing all cars:", e)
        return[]
    finally:
        cur.close()
        conn.close()

# Update car
def update_car(car_id, name, color, plate):
    conn = get_connection()
    cur = conn.cursor()

    try:
        print("DEBUG update_car:", car_id, name, color, plate)
        cur.execute(
          """
            UPDATE CAR
            SET name = %s,
            color=%s,
            plate=%s
            WHERE car_id=%s
        """,
        ( name, color, plate, car_id)
    )
      
        conn.commit()
        return True
    
    except Exception as e:
        print("Error updating car(DB):", e)
        return False
    finally:
        cur.close()
        conn.close()

# Delete car
def delete_car(car_id):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            DELETE FROM CAR
             WHERE car_id = %s
             """,
            (car_id,)
        )
        conn.commit()

        return cur.rowcount
    except Exception as e:
        print("Error deleting a car:", e)
        return None
    finally:
        cur.close()
        conn.close()