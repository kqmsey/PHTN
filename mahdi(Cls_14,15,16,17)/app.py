from signin import signIn
from signout import signOut
from viewall import viewAttendance
from datetime import datetime

def menu():
    print("1. Sign In")
    print("2. Sign Out")
    print("3. View Attendance")
    print("4. Exit")

def start():
    menu()
    numb=input("Enter a number bteween 1 and 4: ")
    match numb:
        case "1":
            name=input("Enter your name")
            time_in=datetime.now()
            signIn(name, time_in)
        case "2":
            name=input("Enter your name")
            time_out=datetime.now()
            signOut(name, time_out)
        case "3":
            viewAttendance()
        case "4":
            print("You are leaving the app now.\nGoodbye")
            exit()
        case _:
            pass

# call the start function
while True:
    start()