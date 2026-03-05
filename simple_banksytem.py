# Simple Banking System
# My list to store created/added staff and customer

# import json
# import os

# def save_data():
#     data = {
#         "staff_list": staff_list,
#         "customers": customers
#     }
#     with open("bank_data.json", "w") as file:
#         json.dump(data, file, indent=4)
        
# def load_data():
#     global staff_list, customers
#     if os.path.exists("bank_data.json"):
#         with open("bank_data.json", "r") as file:
#             data = json.load(file)
#             staff_list = data.get("staff_list", [])
#             customers = data.get("customers", [])
#     else:
#         staff_list = []
#         customers = []
# load_data()

def input_not_empty(prompt):
    value = input(prompt).strip()
    while value == "":
        print("Input cannot be empty. Please try again.")
        value = input(prompt).strip()
    return value


staff_list = []
customers = []
# ---------------- Manager Functions ----------------
# Manager creating a staff
def add_staff():
    username = input_not_empty("Enter new staff username: ")
    password = input_not_empty("Enter new staff password: ")

    # Check if username already exists
    for staff in staff_list:
        if staff["username"] == username:
            print("Staff with this username already exists.")
            return

    staff_list.append({"username": username, "password": password})
    # save_data()
    print(f"Staff '{username}' added successfully!")

# to view created/available staff in the list
def view_staff():
    if not staff_list:
        print("No staff members found.")
        return

    print("\n--- All Staff Members ---")
    for i, staff in enumerate(staff_list, start=1):
        print(f"{i}. Username: {staff['username']}")

# Removing a created/added staff from the list
def remove_staff():
    username = input_not_empty("Enter the staff username to remove: ")

    for staff in staff_list:
        if staff["username"] == username:
            staff_list.remove(staff)
            # save_data()
            print(f"Staff '{username}' removed successfully.")
            return

    print("No staff found with that username.")
    
# Restrict or unrestrict a customer account
def restrict_customer_account():
    acc_num = input_not_empty("Enter customer account number: ")
    for cust in customers:
        if cust["account_number"] == acc_num:
            cust["is_restricted"] = not cust["is_restricted"]
            status = "restricted" if cust["is_restricted"] else "unrestricted"
            print(f"Customer account {acc_num} is now {status}.")
            # save_data()
            return
    print("Customer not found.")


# View all customers
def view_all_customers():
    if not customers:
        print("No customers available.")
        return
    print("\n--- All Customers ---")
    for c in customers:
        status = "Restricted" if c["is_restricted"] else "Active"
        print(f"Name: {c['name']} | Acc No: {c['account_number']} | Balance: {c['balance']} | Status: {status}")


# Update or reset a customer's balance
def reset_customer_balance():
    acc_num = input_not_empty("Enter customer account number: ")
    for cust in customers:
        if cust["account_number"] == acc_num:
            new_balance = float(input_not_empty("Enter new balance amount: "))
            cust["balance"] = new_balance
            # save_data()
            print(f"Balance for account {acc_num} updated successfully.")
            return
    print("Customer not found.")


# Change staff password
def change_staff_password():
    username = input_not_empty("Enter staff username to change password: ")
    for staff in staff_list:
        if staff["username"] == username:
            new_pass = input_not_empty("Enter new password: ")
            staff["password"] = new_pass
            # save_data()
            print(f"Password for staff '{username}' updated successfully.")
            return
    print("Staff not found.")

# calling the functions
def manager_menu():
    while True:
        print("\n=== Manager Menu ===")
        print("1. Add Staff")
        print("2. View All Staff")
        print("3. Remove Staff")
        print("4. Restrict/Unrestrict Customer Account")
        print("5. View All Customers")
        print("6. Update/Reset Customer Balance")
        print("7. Change Staff Password")
        print("8. Back to Main Menu")

        choice = input("Enter your choice (1-8): ")

        if choice == "1":
            add_staff()
        elif choice == "2":
            view_staff()
        elif choice == "3":
            remove_staff()
        elif choice == "4":
            restrict_customer_account()
        elif choice == "5":
            view_all_customers()
        elif choice == "6":
            reset_customer_balance()
        elif choice == "7":
            change_staff_password()
        elif choice == "8":
            print("Returning to main menu...")
            break
        else:
            print("Invalid choice, please try again.")
# ---------------- Manager Ends ----------------


# ---------------- staff Functions ----------------
# Staff creating a customer
def create_customer_account():
    name = input_not_empty("Enter customer full name: ")
    account_number = str(1000 + len(customers) + 1)  # auto-generate
    customer = {
        "account_number": account_number,
        "name": name,
        "balance": 0.0,
        "is_restricted": False,
        "pin": None  # customer will set this later
    }
    customers.append(customer)
    # save_data()
    print(f"Customer account created successfully! Account Number: {account_number}")
    print("Note: Customer will need to set a PIN before using the account.")

# Staff depositing into created customer account
def deposit_to_customer():
    acc_num = input_not_empty("Enter customer account number: ")
    amount = float(input_not_empty("Enter amount to deposit: "))

    for cust in customers:
        if cust["account_number"] == acc_num:
            cust["balance"] += amount
            # save_data()
            print(f"Deposited {amount}. New balance: {cust['balance']}")
            return
    print("Customer not found.")
 
# Staff withdrawing from customer account
def withdraw_for_customer():
    acc_num = input_not_empty("Enter customer account number: ")
    amount = float(input_not_empty("Enter amount to withdraw: "))

    for cust in customers:
        if cust["account_number"] == acc_num:
            if cust["is_restricted"]:
                print("This account is restricted. Withdrawal not allowed.")
                return
            if cust["balance"] < amount:
                print("Insufficient funds.")
                return
            cust["balance"] -= amount
            # save_data()
            print(f"Withdrawal successful. New balance: {cust['balance']}")
            return
    print("Customer not found.")

# Staff checking customer account balance
def check_customer_balance():
    acc_num = input_not_empty("Enter customer account number: ")
    for cust in customers:
        if cust["account_number"] == acc_num:
            print(f"Customer: {cust['name']}, Balance: {cust['balance']}")
            return
    print("Customer not found.")

# Staff restricting customer account
def toggle_customer_restriction():
    acc_num = input_not_empty("Enter customer account number: ")
    for cust in customers:
        if cust["account_number"] == acc_num:
            cust["is_restricted"] = not cust["is_restricted"]
            status = "restricted" if cust["is_restricted"] else "unrestricted"
            # save_data()
            print(f"Customer account {acc_num} is now {status}.")
            return
    print("Customer not found.")

# Calling the functions
def staff_menu():
    while True:
        print("\n=== Staff Menu ===")
        print("1. Create Customer Account")
        print("2. Deposit to Customer")
        print("3. Withdraw for Customer")
        print("4. Check Customer Balance")
        print("5. Restrict/Unrestrict Customer")
        print("6. Logout")

        choice = input("Enter your choice: ")

        if choice == "1":
            create_customer_account()
        elif choice == "2":
            deposit_to_customer()
        elif choice == "3":
            withdraw_for_customer()
        elif choice == "4":
            check_customer_balance()
        elif choice == "5":
            toggle_customer_restriction()
        elif choice == "6":
            print("Logging out...")
            break
        else:
            print("Invalid choice, please try again.")    
# ---------------- staff Ends ----------------    

# ---------------- customer Functions ----------------

def set_customer_pin(customer):
    if customer["pin"] is not None:
        print("You have already set your PIN.")
        return
    pin = input_not_empty("Create a 4-digit PIN: ")
    if len(pin) != 4 or not pin.isdigit():
        print("PIN must be exactly 4 digits.")
        return
    customer["pin"] = pin
    # save_data()
    print("PIN set successfully! You can now log in and use your account securely.")

# Customer checking balance
def check_my_balance(customer):
    pin = input_not_empty("Enter your 4-digit PIN to view balance: ")
    if pin != customer["pin"]:
        print("Incorrect PIN.")
        return
    print(f"Your current balance is: {customer['balance']}")

# Customer making transfer to another customer
def transfer_money(customer):
    if customer["is_restricted"]:
        print("Your account is restricted. You cannot transfer money.")
        return

    pin = input("Enter your 4-digit PIN to continue: ")
    if pin != customer["pin"]:
        print("Incorrect PIN.")
        return

    receiver_acc = input_not_empty("Enter receiver's account number: ")
    amount = float(input_not_empty("Enter amount to transfer: "))

    if amount > customer["balance"]:
        print("Insufficient funds.")
        return

    for receiver in customers:
        if receiver["account_number"] == receiver_acc:
            customer["balance"] -= amount
            receiver["balance"] += amount
            # save_data()
            print(f"Transfer successful! You sent {amount} to {receiver['name']}.")
            print(f"Your new balance is: {customer['balance']}")
            return

    print("Receiver account not found.")
# Calling the functions
def customer_menu(customer):
    while True:
        print(f"\n=== Welcome {customer['name']} ===")
        print("1. Check Balance")
        print("2. Transfer Money")
        print("3. Logout")

        choice = input_not_empty("Enter your choice: ")

        if choice == "1":
            check_my_balance(customer)
        elif choice == "2":
            transfer_money(customer)
        elif choice == "3":
            print("Logging out...")
            break
        else:
            print("Invalid choice, please try again.")
# function to require pin from customer to use service
# ---------------- Customer Ends ----------------

# ---------------- Main Menu ----------------
def main_menu():
    while True:
        print("\n=== Welcome to Simple Bank System ===")
        print("1. Manager Login")
        print("2. Staff Login")
        print("3. Customer Login")
        print("4. Exit")
        
        choice = input_not_empty("Enter your choice (1-4): ")

        if choice == "1":
            # for manager
            print("\n--- Manager Login ---")
            username = input_not_empty("Enter manager username: ")
            password = input_not_empty("Enter manager password: ")
            
            # Temporary login (no DB yet)
            if username == "admin" and password == "admin":
                print("Login successful!")
                manager_menu()
            else:
                print("Invalid login details.")

        elif choice == "2":
            # for staff
            print("\n--- Staff Login ---")
            username = input_not_empty("Enter staff username: ")
            password = input_not_empty("Enter staff password: ")

            # Check if staff exists
            for staff in staff_list:
                 if staff["username"] == username and staff["password"] == password:                    
                     print(f"Welcome, {username}!")
                     staff_menu()
                     break
            else:
                 print("Invalid login credentials.")

        elif choice == "3":
            print("\n--- Customer Login ---")
            acc_num = input_not_empty("Enter your account number: ")
            found = False
            for cust in customers:
                if cust ["account_number"] == acc_num:
                    found = True
                    # Check if the customerhas a PIN
                    if cust["pin"] is None:
                        print("You have not set a PIN yet.")
                        set_customer_pin(cust)
                        break
                    # Ask for PIN if already created
                    pin = input("Enter your 4-digits PIN: ")
                    if pin == cust["pin"]:
                        print(f"welcome,{cust['name']}!")
                        customer_menu(cust)
                    else:
                        print("Incorrect PIN.")
                        break
            if not found:
                print("Account not found. Please contact staff to create one thank you")        
    
        elif choice == "4":
            # for login out
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")

# Run the main menu
main_menu()