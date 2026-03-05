#class5
#comparison operator

#print(2==4) 

A=28
#print(A>7) 

fruits1 = ["apple", "banana", "cherry"]
fruits2 = ["apple", "banana", "cherry"] 

print(fruits1==fruits2)

user = { "Email": "asm@gmail.com", 
        "password": "12345"}

person = ["asm@gmail.com", "12345"]

print(user["Email"]==person[0])  

username= "askareto "
new = username.strip() 

print(len(new),new)  # 8 askareto 

a = 39
b = 28

print(a<=b and b<=a)
print(a<=b or b<=a) 
print(not(a>=b)) 


#identity Operator

A = "Muhammad"
B = "Muhammad"
C = A 

print(C is A )  # True 
print(B is A )  # True 

#when it is a string it does not target memory location of the object but rather the values.

fruits1 = ["apple", "banana", "cherry"]
fruits2 = ["apple", "banana", "cherry"] 
fruits3 = fruits1

'''print(fruits3 is fruits1)  # True
print(fruits3 is fruits2)  # False 
print(fruits3==fruits2) #True (== this checks the value not memory)'''

#membership operator

inst = "HiiT PLC"

print("i" in inst)  # True 
print("HT" in inst)  # False 

#BITWISE OPERATORS 

print(5&7) 
print(5|3)