#class 7
#for a variable in iterable_object:

# Using List
cars=["Camry","Civic","Accord"]
for items in cars:
    print(cars)

# Using Tuple
fruits=("mango","cherry","apple")
for item in fruits:
    print(fruits)

# Using break on List
cars=["Camry","Civic","Accord"]
for items in cars:
    if items=="Camry":
       break
    print(items)

# Using continue on List
cars=["Camry","Civic","Accord"]
for items in cars:
    if items=="Camry":
       continue
    print(items)

# Using continue on List on specific character
text="faruq"
for char in text:
    if char == "a":
        continue
    print(char)

#a=1
#while a <= 1000:
#    a+=1
#    print(a)   

# in other to skipp

a=1
while a < 1000:
    a+=1
    if a>200 and a<250:
        continue 
    print(a)          