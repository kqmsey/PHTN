import json
username=input("Enter your username: ")    
password=input("Create a pssword: ")
Cls_18_EXS=username.lowercase() + ".text"
with open (Cls_18_EXS,"r") as userFile:
    userData=userFile.read()
    # converting the userDta topython using json madule
    user=json.loads(userData)
    stored_username=user["username"]
    stored_password=user["password"]
    if stored_username == username and stored_password == password:
        print("Login successfull")
    else:
        print("Invalid username and password")    