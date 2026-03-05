#class 8
#python function
def greet(): #greet is the function_name
    #block of code
    print("welcome to python function class")
    #calling of function_name(greet)
greet()
greet() #reusable

#FUNCTION PARAMETER:predefined argument or varible giving to the function during function defination
def sumNumber(a,b): #(a,b) are the function parameters that is variable in parenthesis()
    print(a+b)
sumNumber(32,54) #a=32,b=54(ordered arrangement)
sumNumber(78,19) #reusable

#EXERCISE:
# to get unordered arrangement,we define it that is;
def diffNumber(b=14,a=6):
    print(b-a)
diffNumber(14,6)

def numberdiv(m):
    print(m/3) # dividence(divition)
numberdiv(12)
numberdiv(18)

def numbermod(k):
    print(k%5) #modulus(remainder)
numbermod(38)    

#Arbitary Argument;
#function to print the name of a man children
def manChildren(*children): #arbitary argument meaning not nowing the exact  number of children
    print(children) # print as a list
    print(children[0]) # printing the first name using index
    for child in children: #loop when having many name we used it to call them at once
        print(child)
#manChildren("umar","ummul","sadiq") # here, the exact number is defined
manChildren("umar","ummul","sadiq","jude","ali","faruq")#for the loop
manChildren=["umar","ummul","sadiq","jude","ali","faruq"]
for child in manChildren:
    if child=="jude":
       continue
    print(child)

for child in manChildren:
    if child=="sadiq":
        break
    print(child)
#FUNCTION PARAMETER:predefined argument or varible giving to the function during function defination
def sumNumber(a,b): #(a,b) are the function parameters that is variable in parenthesis()
    print(a+b)
sumNumber(32,54) #a=32,b=54(ordered arrangement)
sumNumber(78,19) #reusable

#EXERCISE:
# to get unordered arrangement,we define it that is;
def diffNumber(b=14,a=6):
    print(b-a)
diffNumber(14,6)

def numberdiv(m):
    print(m/3) # dividence(divition)
numberdiv(12)
numberdiv(18)

def numbermod(k):
    print(k%5) #modulus(remainder)
numbermod(38)    

#Arbitary Argument;
#function to print the name of a man children
def manChildren(*children): #arbitary argument meaning not nowing the exact  number of children
    print(children) # print as a list
    print(children[0]) # printing the first name using index
    for child in children: #loop when having many name we used it to call them at once
        print(child)
#manChildren("umar","ummul","sadiq") # here, the exact number is defined
manChildren("umar","ummul","sadiq","jude","ali","faruq",)#for the loop
manChildren=["umar","ummul","sadiq","jude","ali","faruq"]
for child in manChildren:
    if child=="jude":
       continue
    print(child)

for child in manChildren:
    if child=="sadiq":
        break
    print(child)


manChildren=["umar","ummul","sadiq","jude","ali","faruq",]
a=0
while a < len(manChildren): #len is use to know the number of strings 
    a+=1  
    print(manChildren)
  
