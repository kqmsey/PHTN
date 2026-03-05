#class 3
#adding items to a list
fruits = ["mango"]
fruits.append("orange") #list.append
fruits.insert(0,"banana") #list.insert while the 0 is an index which the item will take the position of the wanted item
print(fruits)

colours = ["red,blue,green"]
colours.extend(fruits)
print(colours) #adding fruits to colours

#removing items from a list
#list of students
students_name = ["ali","umar","faruq"]
students_name.remove("ali") #that will remove ali from the list of students name
print(students_name)

students_name.pop(1)
print(students_name) #removing item using index position

students_name.clear()
#print(students_name) #clears the items inthe list

del students_name
#print(students_name) #prints amn error because the list no longer exist

#sorting item in acsending order
fruits.sort
#print(fruits)

#sorting item in descending order
fruits.sort(reverse = True)
#print(fruits)

