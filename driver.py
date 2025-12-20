from database.db_driver import create_driver, get_driver_by_email, get_connection
from database.db_bookings import get_booking_by_driver, update_booking_status
from modules.booking import cancel_booking
from database.db_cars import create_car, get_car_by_driver, update_car

# Sign Up portal for drivers
def driver_signup():
    print("\n----- Driver Sign Up Here -----")
    name = input("Name: ")
    email = input("Email: ")
    gender = input("Gender (male/ female): ")
    status = input("Your status (available/busy/inactive): ")
    vehicle_number = input("Vehicle plate number: ")
    password = input("Choose a password: ")

    if get_driver_by_email(email):
        print("A driver with this email already exists.") # if email adress was used before
        return
    
    driver_id = create_driver(name, email, gender, status, vehicle_number, password)

    if driver_id:
        print(f"Driver account created, your driver ID is: {driver_id}")
    else:
        print("Error creating a driver account")
        return

# Login portal for drivers
def driver_login():
    print("\n----- Driver Log In ------")
    email = input("Email: ")
    password = input("Password: ")

    driver = get_driver_by_email(email)
    if not driver:
        print("No driver found with this email")
        return None
    
    driver_id, name, email, gender, status, vehicle_number, stored_password = driver

    if password != stored_password:
        print("Incorrect password.")
        return None
    print(f"Welcome back, {name}!")
    return driver_id

# view assigned bookings in driver panel
def view_assigned_bookings(driver_id):
    conn=get_connection()
    cur=conn.cursor()

    try:
        cur.execute("""
                    SELECT booking_id,
                    customer_id,
                    pickup_location,
                    dropoff_location,
                    gender_preference,
                    booking_time,
                    status
                    FROM BOOKING
                    WHERE driver_id = %s""", (driver_id,))
        
        bookings = cur.fetchall()
        
        if not bookings:
            print("You do not have any bookings.")
            return
    
        print("\n------ My Bookings -----")
        for b in bookings:
            print("====================")
            print(f"Booking ID: {b[0]}")
            print(f"Customer ID: {b[1]}")
            print(f"From {b[2]} to {b[3]}")
            print(f"Gender preference: {b[4]}")
            print(f"Date and time: {b[5]}")
            print(f"Status: {b[6]}")

    except Exception as e:
        print("Error viewing booking: ", e)
        return False
    finally:
        cur.close()
        conn.close()

# complete a booking
def complete_booking(driver_id):
    conn = get_connection()
    cur = conn.cursor()

    try:
        print("\n-----Complete booking-----")
        booking_id = input("Enter booking ID to complete: ")
        if not booking_id.isdigit():
            print("Invalid booking ID.")
            return False
        
        cur.execute("""
                    SELECT status
                    FROM BOOKING
                    WHERE booking_id = %s AND driver_id = %s""", (booking_id, driver_id))
        row = cur.fetchone()
        if not row:
            print("Booking not found for this driver.")
            return False
        
        booking_status = row[0]
        if booking_status == "completed":
            print("Booking is already completed.")
            return False
        if booking_status == "cancelled":
            print("Booking is cancelled.")
            return False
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
        print("Booking completed, your status is now 'available'")
        return True
    except Exception as e:
        print("Error completing the booking: ", e)
        return False
    finally:
        cur.close()
        conn.close()
    

# set status to 'available', 'busy' or 'offline'
def set_driver_status(driver_id, new_status):
    conn=get_connection()
    cur = conn.cursor()

    try:
        cur.execute("""
                    UPDATE DRIVER
                    SET status = %s
                    WHERE driver_id = %s""", (new_status, driver_id))
        conn.commit()
        print(f"Status updated to '{new_status}'")
        return True
    except Exception as e:
        print("Error updating status: ", e)
        return False
    
    finally:
        cur.close()
        conn.close()

# create driver menu
def driver_menu(driver_id):
    while True:
        print("\n----- Driver Menu -----")
        print("1. View my bookings")
        print("2. Complete a booking")
        print("3. Register / update my car")
        print("4. Set status")
        print("5. Cancel a booking")
        print("6. Log out")

        choice = input("Choose: ")

        if choice == "1":
            view_assigned_bookings(driver_id) # view bookings
        elif choice =="2":
            complete_booking(driver_id)      # complete booking
        elif choice=="3":
            register_or_update_car(driver_id)
        elif choice=="4":                     # set driver status
            print("\n---- Set status----")
            print("1. available")
            print("2. busy")
            print("3. offline")
            opt = input("Choose: ")
            if opt == "1":
                set_driver_status(driver_id, "available")
            elif opt == "2":
                set_driver_status(driver_id, "busy")
            elif opt == "3":
                set_driver_status(driver_id, "offline")
            else:
                print("Invalid option.")
        elif choice == "5":
            booking_id = int(input("Enter booking ID to cancel: "))
            cancel_booking(booking_id)        
        elif choice=="6": 
            set_driver_status(driver_id, "offline")           # log out
            print("Logged out")
            return
        else:
            print("Invalid choice.")

# create driver panel
def driver_app():
    while True:
        print("\n----Driver Panel----")
        print("1. Sign up")
        print("2. Log in")
        print("3. Exit")

        choice = input("Choose: ")
        if choice =="1":
            driver_signup()
        elif choice=="2":
            driver_id = driver_login()
            if driver_id:
                driver_menu(driver_id)
        elif choice=="3":
            print("See you soon!")
            break
        else:
            print("Error")

# Register or update a car
def register_or_update_car(driver_id):
    print("\n----- Car Registration -----")

    existing_car = get_car_by_driver(driver_id)
    if existing_car:
        car_id, name, color, plate = existing_car
        print("You have already a registered car:")
        print(f"Car ID: {car_id}")
        print(f"Name: {name}")
        print(f"Color: {color}")
        print(f"Plate: {plate}")

        choice = input("Do you want to update it? (yes/no)").lower()
        if choice != "yes":
            return
        new_name = input(f"Update name: ") or name
        new_color = input(f"Update color: ") or color
        new_plate = input(f"Update plate number: ") or plate

        ok = update_car(car_id, new_name, new_color, new_plate)
        if ok:
            print("Car updated successfully")
        else:
            print("Error updating car from module")
    else:
        print("You have no car registered yet")
        name = input("Car name: ")
        color = input("Car color: ")
        plate = input("Car plate: ")

        car_id = create_car(name, driver_id, color, plate)
        if car_id:
            print(f"Car registered successfully with ID: {car_id}")
        else:
            print("Error registering car")


if __name__=="__main__":
    driver_app()

