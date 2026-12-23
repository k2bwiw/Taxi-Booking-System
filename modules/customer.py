# Import functions from CRUD
from database.passwords import check_password
from database.db_customers import create_customer, get_customer_by_email, update_customer
from database.db_bookings import get_booking_by_customer
from modules.booking import make_booking, cancel_booking, pay_booking

# Make a sign up portal for customers
def signup(name=None, email=None, phone=None, password=None):
    print("\n------ Sign Up Here! -----")
    name = input("Name: ")
    email = input("Email: ")
    password = input("Password: ")

    existing = get_customer_by_email(email) #If an email has been used before
    if existing:
        print("This user is registered already!")
        return
    
    phone = input("Phone number(optional): ") #Phone number is optional
    if phone.strip() == "":
        phone = None

    customer_id = create_customer(name, email, phone, password)
    if customer_id:
        print("Account created!")
    else:
        print("Error creating account!")

# Create a log in portal for existing customers
def login():
    print("\n----- Log In Here -----")
    email = input("Email: ")
    password = input("Password: ")

    customer = get_customer_by_email(email)
    if not customer:
        print("This email does not match any account") # if email is wrong
        return None
    
    customer_id, name, email,phone, stored_password = customer
    
    
    if not check_password(stored_password, password): # if password wrong
        print("Incorrect password!")
        
        choice = input("Reset password? (yes/no):").lower() # If customer wants to reset password
        if choice == "yes":
            new_pass = input("Enter your new password: ")
            rows = update_customer(
            customer_id,
            name,
            email,
            phone,
            new_pass
        )
            print("Password updated")
        return None # wrong password never logs in, whatever the answer was
    print(f"Welcome back, {name}!")
    return customer_id


def pay_for_booking(customer_id): # customer can pay for a booking
    print("\n----- Pay for a booking -----")
    chosen = input("Enter the booking ID you want to pay for: ")

    try:
        booking_id = int(chosen)
    except ValueError:
        print("Invalid booking ID")
        return

    method = input("Payment method (card/cash): ").strip().lower() # choose payment method
    while method not in ("card", "cash"):
        print("Invalid method.")
        method = input("Payment method (card/cash): ").strip().lower()

        
    try:
        amount = float(input("Enter amount to pay: "))
    except ValueError:
        print("Invalid amount.")
        return

    ok, message = pay_booking(customer_id, booking_id, method, amount) # checks and saves the payment
    print(message)


# view bookings in customer panel
def view_booking(customer_id):
    print("\n----- My Bookings -----")
    bookings = get_booking_by_customer(customer_id)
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
def customer_menu():
    while True:
        print("\n ----- CUSTOMER MENU -----")
        print("1. Sign Up")
        print("2. Log In")
        print("3. Exit")
        choice = input("What do you want to do?")

        if choice == "1":
            signup()
        elif choice =="2":
            customer_id = login()
            if customer_id:
                logged_in_menu(customer_id)
        elif choice == "3":
            print("See you soon!")
            break
        else:
            print("Error")

# menu for logged in customers
def logged_in_menu(customer_id):
    while True:
        print("\n --- Logged in---")
        print("1. Make a booking")
        print("2. View my bookings")
        print("3. Pay for a booking")
        print("4. Cancel a booking")
        print("5. Log out")
        choice = input("What do you want to do?")

        if choice == "1":
            make_booking(customer_id)
        elif choice == "2":
            view_booking(customer_id)
        elif choice == "3":
            pay_for_booking(customer_id)
        elif choice == "4":
            booking_id = input("Enter booking ID you want to cancel: ")
            if booking_id.isdigit():
                ok, message = cancel_booking(int(booking_id), customer_id=customer_id)
                print(message)
            else:
                print("Invalid booking ID")
        elif choice == "5":
            break
        else:
            print("Error")

if __name__ == "__main__":
    customer_menu()


    