# #class 18
# #syntax:

# #read content to a file
# file1=open("Cls_18a.text","r") #"r" to read our file Cls_18
# file1Content=file1.read()
# print(file1Content)
# file1.close()

# #write content to a file
# file2=open("Cls_18b.text","w") #"w" to read our file Cls_18
# file2.write("This is to showcace file content for writing content.")
# file2.close()

# #writing another content to Cls_18b.text
# openFile2=open("Cls_18b.text","w")
# openFile2.write("This is another content.")

# #adding another content to Cls_18a.text  by not deleting the previous content using append "a"
# with open("Cls_18a.text","a") as file1b: #by using "with and as" it wil automatically close it self no need to use close()
#     file1b.write("\nThis is to add content to Cls_18a.text")

from random import randint  #solve the issue of if two or more users have the same date i.e same username ,email or phone
username=input("Enter your username (no space in thr name): ")    
email=input("Enter email address: ")
phone=input("Enter phone number: ")
password=input("Create a pssword: ")

# generating random file
file_attach_number=randint(1,8240105611)
# setting the file path
# Cls_18c=username.lowercase() + ".text"

Cls_18c=username+".text"
userData={"username":username,"email":email,"phone":phone,"password":password}
with open("Cls_18c","w") as userFile:
    userFile.write(str(userData))






















# creating a file that will accept a username and a password,and then check the user to see if the file password and the username matches what was stored.
# username=input("Enter your username (no space in thr name): ")    
# password=input("Create a pssword: ")

# Cls_18c=username+".text"
# userData={"username":username,"password":password}
# with open("Cls_18c","w") as userFile:
#     userFile.write(str(userData))
# userFile=open("Cls_18c","r")
# user=userFile.read()
# print(user)

# username=input("Enter your username (no space in thr name): ") 
# password=input("Create a pssword: ")

# if userData==user:
#     print("right")