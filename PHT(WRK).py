#COLLECTING USER'S;
#FIRSTNAME  MIDDLENAME
#LASTNAME   EMAIL-ADDRESS
#PHONE-NUMBER AND HOME-ADDRESS

print("CREATE PROFILE;")
firstname = input("Insert Firstname: ")
middlename = input("Insert Midddlename: ")
lastname = input("Insert Lastname: ")
email_address = input ("Enter Email Address: ")
phone_number = input("Enter Your Phone-Number: ")
home_address = input("Enter Your HOME-Address: ")

fullname  = firstname + " " + middlename + " " + lastname

other_detail1 = email_address 
other_detail2 = phone_number 
other_detail3 = home_address

print ("FULLNAME; ")
print(fullname)

print("OTHER DETAILS;")
print(other_detail1)
print(other_detail2)
print(other_detail3)

profile = fullname.split (" ") + other_detail1.split (" ") + other_detail2.split (" ") + other_detail3.split (" ")
firstname = profile[0]
print(profile) 