# Sign-In function is main collect the staff name, and use the built-In datetime module
#    to tracktime, then add it to the storage
from hh import attendance

def signIn(staff_name, time_in):
    attendance.append({"name":staff_name, "time_in":time_in, "time_out":"Pending"})
    print(f"Hi {staff_name}, welcome to work")