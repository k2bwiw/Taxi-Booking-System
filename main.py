from modules.customer import customer_menu
from modules.driver import driver_app
from modules.admin import admin_app

def main():
    while True:
        print("\n----- Welcome to Start System -----")
        print("1. Customer panel.")
        print("2. Driver panel.")
        print("3. Admin panel.")
        choice = input("Choose an option: ")

        if choice == "1":
            customer_menu()
        elif choice == "2":
            driver_app()
        elif choice == "3":
            admin_app()
        else:
            print("Invalid choice.")

if __name__=="__main__":
    main()

