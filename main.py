from modules.customer import customer_menu
from modules.driver import driver_app
from modules.admin import admin_app
from database.connection import start_database

def main():
    if not start_database():
        return
    while True:
        print("\n----- Welcome to Start System -----")
        print("1. Customer panel.")
        print("2. Driver panel.")
        print("3. Admin panel.")
        print("4. Exit.")
        choice = input("Choose an option: ")

        if choice == "1":
            customer_menu()
        elif choice == "2":
            driver_app()
        elif choice == "3":
            admin_app()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__=="__main__":
    main()

