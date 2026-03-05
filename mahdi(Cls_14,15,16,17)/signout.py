# Sign-Out function is main collect the staff name, and update staff sign-Out time

from hh import attendance

def signOut(staff_name, time_out):
    for staff in attendance:
        if staff["name"] == staff_name:
            staff["time_out"] = time_out
            print(f"Goodbye {staff['name']}")
            break
        elif staff["name"] != staff_name and staff == attendance[-1]:
            print("No staff found with such name")