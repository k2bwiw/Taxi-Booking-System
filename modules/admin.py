# Import all functions needed for admin
from database.passwords import check_password
from database.db_admin import create_admin, get_admin_by_email, get_connection
from database.db_customers import get_all_customers
from database.db_driver import get_all_drivers
from database.db_bookings import get_all_bookings
from database.db_cars import get_all_cars
from database.db_payment import get_all_payments
from modules.booking import cancel_booking

# make a sign up portal for admin
def admin_signup():
    print("\n----- Admin Sign Up -----")
    name = input("Name: ")
    email = input("Email: ")
    password = input("Password: ")

    existing = get_admin_by_email(email)
    if existing:
        print("An admin with email adress already exists.") # if email used before
        return
    
    admin_id = create_admin(name, email, password)

    if admin_id:
        print(f"Admin account created! Your admin ID is: {admin_id}")
    else:
        print("Error creating admin account.")

# make a sign up portal for admin
def admin_login():
    print("\n----- Admin Log in -----")
    email = input("Email: ")
    password = input("Password: ")

    admin = get_admin_by_email(email)
    if not admin:
        print("No admin account with this email.")
        return None
    
    admin_id, name, email, stored_password = admin
    if not check_password(stored_password, password):
        print("Incorrect password!")
        return None
    
    print(f"Welcome back, {name}")
    return admin_id

# view all customers by admin
def view_all_customers():
    print("\n ----- ALL CUSTOMERS -----")
    customers = get_all_customers()
    if not customers:
        print("No customers found.")
        return
    for c in customers:
        customer_id, name, email, phone, password = c
        print(f"Customer ID: {customer_id}")
        print(f"Name: {name}")
        print(f"Email: {email}")
        print(f"Phone: {phone}")
        print("----------------------------")

# view all drivers by admin
def view_all_drivers():
    print("\n ---- ALL DRIVERS ----")
    drivers = get_all_drivers()
    if not drivers:
        print("No drivers found")
        return
    for d in drivers:
        driver_id, name, email, gender, status, plate = d
        print(f"Driver ID: {driver_id}")
        print(f"Name: {name}")
        print(f"Email: {email}")
        print(f"Gender: {gender}")
        print(f"Status: {status}")
        print(f"Plate number: {plate}")
        print("--------------------------")

# view all bookings by admin
def view_all_bookings():
    print("\n ----- ALL BOOKINGS ----")
    bookings = get_all_bookings()
    if not bookings:
        print("No bookings found.")
        return
    for b in bookings:
        print("====================")
        print(f"Booking ID: {b[0]}")
        print(f"Customer ID: {b[1]}")
        print(f"Driver ID: {b[2]}")
        print(f"From {b[3]} to {b[4]}")
        print(f"Gender preference: {b[5]}")
        print(f"Date and time: {b[6]}")
        print(f"Status: {b[7]}")

# view all car list by admin
def view_all_cars():
    print("\n ----- ALL CARS ----- ")
    cars = get_all_cars()
    if not cars:
        print("No cars found")
        return
    for c in cars:
        car_id, name, driver_id, color, plate = c
        print(f"Car ID: {car_id}")
        print(f"Name: {name}")
        print(f"Driver ID: {driver_id}")
        print(f"Color: {color}")
        print(f"Plate number: {plate}")
        print("--------------------------")

# assign drivers to bookings
def assign_driver(booking_id, driver_id):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT booking_time, status
            FROM BOOKING
            WHERE booking_id = %s
            """, (booking_id,)
        )
        booking = cur.fetchone()
        if not booking:
            return False, "Booking does not exist"
        booking_time = booking[0]
        booking_status = booking[1]
        if booking_status != "pending":
            return False, "Booking already has a driver."
        
        cur.execute("""
                    SELECT status FROM DRIVER WHERE driver_id = %s
                    """, (driver_id,))
        driver = cur.fetchone()
        if not driver:
            return False, "Driver not found in the database."
        
        if driver[0] !="available":
            return False, "Driver not available"

        cur.execute("""
                    SELECT booking_id FROM BOOKING
                    WHERE driver_id = %s
                    AND booking_time = %s
                    AND status != "cancelled"
                    """, (driver_id, booking_time))
        overlapping = cur.fetchone()
        if overlapping:
            return False, "Driver has another booking at this time."
        
        cur.execute("""
                    UPDATE BOOKING
                    SET driver_id = %s, status = "assigned"
                    WHERE booking_id = %s
                    """, (driver_id, booking_id))
        
        cur.execute("""
                    UPDATE DRIVER
                    SET status = "busy"
                    WHERE driver_id = %s
                    """, (driver_id,))
        
        conn.commit()
        return True, "Driver assigned successfully!"
    
    except Exception as e:
        return False, f"Error assigning driver: {e}"
    
    finally:
        cur.close()
        conn.close()


 # view all payments list by admin
def view_all_payments():
    print("\n ---- ALL PAYMENTS ----")
    payments = get_all_payments()
    if not payments:
        print("No payments found")
        return
    for p in payments:
        payment_id, booking_id, method, fare, status = p
        print(f"Payment ID: {payment_id}")
        print(f"Booking ID: {booking_id}")
        print(f"Method: {method}")
        print(f"Fare: {fare}")
        print(f"Status: {status}")
        print("---------------------------")

# create the admin menu
def admin_menu(admin_id):
    while True:
        print("\n----Admin Menu ----")
        print("1. View all customers")
        print("2. View all drivers")
        print("3. View all bookings")
        print("4. View all cars")
        print("5. View all payments")
        print("6. Assign driver")
        print("7. Cancel a booking")
        print("8. Log Out")

        choice=input("Choose: ")
        if choice == "1":
            view_all_customers()
        elif choice=="2":
            view_all_drivers()
        elif choice=="3":
            view_all_bookings()
        elif choice=="4":
            view_all_cars()
        elif choice=="5":
            view_all_payments()
        elif choice=="6":
            booking_id = input("Enter booking ID to assign: ")
            driver_id = input("Enter driver ID to assign: ")
            if booking_id.isdigit() and driver_id.isdigit():
                ok, message = assign_driver(int(booking_id), int(driver_id))
                print(message)
            else:
                print("IDs must be numbers.")
        elif choice == "7":
            booking_id = input("Enter the booking ID you want to cancel: ")
            if booking_id.isdigit():
                ok, message = cancel_booking(int(booking_id))
                print(message)
            else:
                print("Invalid booking ID.")
        elif choice=="8":
            print("Admin logged out")
            break
        else:
            print("Invalid choice")

# create the admin app
def admin_app():
    while True:
        print("\n ---- Admin Panel ----")
        print("1. Sign up")
        print("2. Log in")
        print("3. Exit")

        choice = input("Choose: ")

        if choice =="1":
            admin_signup()
        elif choice =="2":
            admin_id = admin_login()
            if admin_id:
                admin_menu(admin_id)
        elif choice == "3":
            print("Exit admin panel")
            break
        else:
            print("Invalid choice")

if __name__=="__main__":
    admin_app()
