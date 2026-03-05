#class 1

#list of fruits
fruits = ["Orange","Banana","Apple","Guiava"]
#acessing the list of items using index
print(fruits[0])
print(fruits[1])

#tuples of cars
cars=("benz","camry","lexus")
#accessing the tuple item using index
print(cars [0]) #that's benz

#range type
# create range of numbers from 0 to 100
numbers=range(0,100)
print(numbers[67])

# complex numbers
a = 4+6j
b =2+3j
print(a+b) #that's 6+9j

# dictionary of a person
person={
    "name":"faruq",
    "age":"12",
    "gender":"male",
    "mail":"faruq@yahoo.com"
    }
#accessing dict item
print(person["gender"])
print(person["mail"])
#changing the dictionary key item values
person ["name"]="ali"
print(person)
person["phone_nummber"]=123456677
print(person)

# set of animals
animals={"fox","hyena","honeybadger",}
print(animals)
for item in animals:
    print(item)
print(type(animals)) #<class 'set'> that's to check for your data type
text = "this is to demonstrate str len"
print(len(text))

#list of students
students=[
    {"name":"alh.bukar","net worth":"200000"},
    {"name":"buhari","net worth":"60000"},
    {"name":"mukhtar","net worth":"8000"},
]
print(students[1]["net worth"])