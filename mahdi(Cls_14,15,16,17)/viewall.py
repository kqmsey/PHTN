from hh import attendance
# View All Staff function is main display the all staff from the list

def viewAttendance():
    for staff in attendance:
        print(attendance.index(staff) +1, staff["name"], staff["time_in"], staff["time_out"])