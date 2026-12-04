
from getpass import getpass

from auth.authentication import (
    create_employee_table,
    seed_employee_directory,
    register_employee,
    login_employee
)


def authenticate_employee():

    # Initialise database and trusted employee directory
    create_employee_table()
    seed_employee_directory()

    while True:

        print("\n========== IT HELPDESK ==========")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("\nSelect an option: ").strip()

        # EMPLOYEE REGISTRATION
        if choice == "1":

            print("\n========== EMPLOYEE REGISTRATION ==========")

            employee_id = input("Company Username: ").strip().lower()

            password = getpass("Create Password: ")
            confirm_password = getpass("Confirm Password: ")

            if not employee_id or not password:
                print("\nUsername and password are required.")
                continue

            if password != confirm_password:
                print("\nPasswords do not match.")
                continue

            if len(password) < 8:
                print("\nPassword must contain at least 8 characters.")
                continue

            if register_employee(employee_id, password):
                print("\nRegistration successful! Please login.")
            else:
                print(
                    "\nRegistration failed. "
                    "Employee may not exist in the company directory "
                    "or may already be registered."
                )

        # EMPLOYEE LOGIN
        elif choice == "2":

            print("\n========== EMPLOYEE LOGIN ==========")

            employee_id = input("Company Username: ").strip().lower()
            password = getpass("Password: ")

            if login_employee(employee_id, password):
                print("\nLogin successful!")
                return employee_id

            print("\nInvalid Employee ID or Password.")

        # EXIT
        elif choice == "3":

            print("\nThank you for visiting!")
            return None

        else:
            print("\nInvalid option. Please try again.")
