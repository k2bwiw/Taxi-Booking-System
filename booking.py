from datetime import datetime
from database.db_bookings import create_booking, get_booking_by_customer, get_connection
from database.db_driver import get_all_drivers

def make_booking(customer_id):
    print("\n---- Make booking ----")
    pickup_location = input("Pick up location: ")
    dropoff_location = input("Drop off location: ")
    gender_preference = input("Choose the gender of your driver (male/female/any): ").lower()
    drivers = get_all_drivers()
    if not drivers:
        print("No drivers available")
        return
    if gender_preference in ("male", "female"):
        drivers = [d for d in drivers if d[3].lower()==gender_preference]
    if not drivers:
            print(f"No {gender_preference} drivers available")
            return
    print("\nAvailable drivers:")
    for d in drivers:
            print(f"ID:{d[0]} \ Name: {d[1]} \ Gender:{d[3]} \ Vehicle:{d[4]}")
            
    chosen_id = input("Enter the driver ID you want to choose: ")

    try:
        chosen_id_int=int(chosen_id)
    except ValueError:
        print("Invalid driver ID")
        return
    valid_ids = [d[0] for d in drivers]
    if chosen_id_int not in valid_ids:
        print("Driver ID not found in the list")
        return
            
    booking_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status = "pending"

    booking_id = create_booking(
        customer_id=customer_id,
        driver_id=chosen_id_int,
        pickup_location=pickup_location,
        dropoff_location=dropoff_location,
        gender_preference=gender_preference,
        booking_time=booking_time,
        status=status
    )

    if booking_id:
        print(f"Booking created! Your booking ID is: {booking_id}")
    else:
        print("Error creating booking")


def view_bookings(customer_id):
     print("\n---- My bookings ----")
     bookings = get_booking_by_customer(customer_id)
     if not bookings:
          print("You have no bookings to show")
          return
     
     for b in bookings:
          print("----------")
          print(f"Booking ID: {b[0]}")
          print(f"Driver ID: {b[2]}")
          print(f"From: {b[3]}")
          print(f"To: {b[4]}")
          print(f"Gender preference: {b[5]}")
          print(f"Time: {b[6]}")
          print(f"Status: {b[7]}")
          print("-----------")

def cancel_booking(booking_id):
     conn = get_connection()
     cur = conn.cursor()

     try:
        cur.execute("""
                      SELECT status, driver_id
                      FROM BOOKING
                      WHERE booking_id = %s
                      """, (booking_id,))
        row = cur.fetchone()

        if not row:
             print("Booking not found.")
             return False
        status, driver_id = row
        if status == "cancelled":
             print("Booking is already cancelled.")
             return False
        if status == "completed":
             print("Completed booking cannot be cancelled.")
             return False
        
        cur.execute("""
                    UPDATE BOOKING
                    SET status = 'cancelled'
                    WHERE booking_id = %s""", (booking_id,))
        
        if driver_id is not None:
             cur.execute("""
                         UPDATE DRIVER
                         SET status = 'available'
                         WHERE driver_id = %s""",(driver_id,))
             conn.commit()
             print("Booking cancelled successfully.")
             return True
     except Exception as e:
          print("Error cancelling booking: ", e)
          return False
     finally:
          cur.close()
          conn.close()
