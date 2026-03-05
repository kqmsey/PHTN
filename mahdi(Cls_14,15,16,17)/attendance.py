from datetime import datetime
# Dictionary to hold attendance records
# Format:{serial_no:{"name, sign_in:time, sign_out:time"}}
attendance = {}

def sign_in(serial, name):
  if serial in attendance and attendance[serial]["sign_out"] == "":
    print(f"{name} is already signed in")
  else:
    attendance[serial] = {
      "name": name,
      "sign_in": datetime.now().strftime("%Y-%m-%d %H:%M:%s"),
      "sign_out": ""
    }
    print(f"{name} signed in successfully!")

    def sign_out(serial):