from datetime import datetime
from database.db_bookings import create_booking, get_booking_by_customer, get_booking_by_id, update_booking_status, get_connection
from database.db_driver import get_all_drivers
from database.db_payment import create_payment, get_payment_by_booking

# The functions below hold the booking rules. They don't print or ask for input,
# they return (True/False, message) so both the Python menu and the website can use them.

# Drivers that are free, optionally only male/female
# d = (driver_id, name, email, gender, status, vehicle_number)
def get_available_drivers(gender_preference="any"):
    drivers = [d for d in get_all_drivers() if d[4] == "available"] # only free drivers
    if gender_preference in ("male", "female"):
        drivers = [d for d in drivers if (d[3] or "").lower() == gender_preference]
    return drivers

# Create a booking with a chosen driver
def book_ride(customer_id, driver_id, pickup_location, dropoff_location, gender_preference="any"):
    if not pickup_location.strip() or not dropoff_location.strip():
        return False, "Pick up and drop off locations are required."
    if gender_preference not in ("male", "female"):
        gender_preference = "any"

    valid_ids = [d[0] for d in get_available_drivers(gender_preference)]
    if driver_id not in valid_ids:
        return False, "That driver is not available."

    booking_id = create_booking(
        customer_id=customer_id,
        driver_id=driver_id,
        pickup_location=pickup_location.strip(),
        dropoff_location=dropoff_location.strip(),
        gender_preference=gender_preference,
        booking_time=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        status="pending"
    )
    if booking_id:
        return True, f"Booking created! Your booking ID is: {booking_id}"
    return False, "Error creating booking"

# Customer pays for one of their bookings
def pay_booking(customer_id, booking_id, method, amount):
    booking = get_booking_by_id(booking_id)
    if not booking or booking[1] != customer_id: # must be this customer's booking
        return False, "Booking not found."
    if booking[7] == "cancelled":
        return False, "This booking is cancelled."
    if get_payment_by_booking(booking_id):
        return False, "A payment record already exists for this booking"
    if method not in ("card", "cash"):
        return False, "Payment method must be card or cash."
    if amount <= 0:
        return False, "Amount must be more than 0."

    if not create_payment(booking_id, method, "paid", amount):
        return False, "Error creating payment."
    if update_booking_status(booking_id, "paid"):
        return True, "Payment completed."
    return False, "Error updating payment."

# customer_id / only_driver_id: if given, the booking must belong to that person
def cancel_booking(booking_id, customer_id=None, only_driver_id=None):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute("""
                    SELECT status, driver_id, customer_id
                    FROM BOOKING
                    WHERE booking_id = %s
                    """, (booking_id,))
        row = cur.fetchone()

        if not row:
            return False, "Booking not found."
        status, driver_id, booking_customer_id = row
        if customer_id is not None and booking_customer_id != customer_id:
            return False, "Booking not found." # not this customer's booking
        if only_driver_id is not None and driver_id != only_driver_id:
            return False, "Booking not found." # not this driver's booking
        if status == "cancelled":
            return False, "Booking is already cancelled."
        if status == "completed":
            return False, "Completed booking cannot be cancelled."

        cur.execute("""
                    UPDATE BOOKING
                    SET status = 'cancelled'
                    WHERE booking_id = %s""", (booking_id,))

        if driver_id is not None:
            cur.execute("""
                        UPDATE DRIVER
                        SET status = 'available'
                        WHERE driver_id = %s""", (driver_id,))
        conn.commit() # save changes even when the booking has no driver
        return True, "Booking cancelled successfully."
    except Exception as e:
        return False, f"Error cancelling booking: {e}"
    finally:
        cur.close()
        conn.close()

# Driver marks one of their bookings as completed
def complete_booking(driver_id, booking_id):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute("""
                    SELECT status
                    FROM BOOKING
                    WHERE booking_id = %s AND driver_id = %s""", (booking_id, driver_id))
        row = cur.fetchone()
        if not row:
            return False, "Booking not found for this driver."
        if row[0] == "completed":
            return False, "Booking is already completed."
        if row[0] == "cancelled":
            return False, "Booking is cancelled."

        # mark booking as completed
        cur.execute("""
                    UPDATE BOOKING
                    SET status = 'completed'
                    WHERE booking_id=%s AND driver_id=%s""", (booking_id, driver_id))

        # set driver back to available as soon as the booking is completed
        cur.execute("""
                    UPDATE DRIVER
                    SET status = 'available'
                    WHERE driver_id = %s""", (driver_id,))

        conn.commit()
        return True, "Booking completed, your status is now 'available'"
    except Exception as e:
        return False, f"Error completing the booking: {e}"
    finally:
        cur.close()
        conn.close()


# ----- Python menu versions (ask with input() and print the result) -----

def make_booking(customer_id):
    print("\n---- Make booking ----")
    pickup_location = input("Pick up location: ")
    dropoff_location = input("Drop off location: ")
    gender_preference = input("Choose the gender of your driver (male/female/any): ").lower()
    if gender_preference not in ("male", "female"):
        gender_preference = "any"

    drivers = get_available_drivers(gender_preference)
    if not drivers:
        print("No drivers available" if gender_preference == "any" else f"No {gender_preference} drivers available")
        return
    print("\nAvailable drivers:")
    for d in drivers:
        print(f"ID: {d[0]} | Name: {d[1]} | Gender: {d[3]} | Vehicle: {d[5]}")

    chosen_id = input("Enter the driver ID you want to choose: ")
    if not chosen_id.isdigit():
        print("Invalid driver ID")
        return

    ok, message = book_ride(customer_id, int(chosen_id), pickup_location, dropoff_location, gender_preference)
    print(message)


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
