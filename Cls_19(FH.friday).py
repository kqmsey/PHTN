import json
import os

# Function to collect user input
def user_input():
    username = input("Enter your username: ")
    email = input("Enter your email: ")
    password = input("Enter your password: ")
    return username, email, password

# Function to load json file data
def load_json_file_data(file_path):
    if os.path.exists(file_path):
        with open(file_path, 'r') as json_file:
            data = json.load(json_file)
            return data
    else:
        return []
    
# Function to check user credentials
def check_credentials(email, password):
    #load the json file data
    file_path = 'user_data.json'
    ex_file = load_json_file_data(file_path)

    for user in ex_file:
        if user['email'] == email and user['password'] == password:
            return True
    return False

def main():
    username, email, password = user_input()
    if check_credentials(email, password):
        print(f"Welcome back, {username}!")
    else:
        print("Invalid email or password.")
main()