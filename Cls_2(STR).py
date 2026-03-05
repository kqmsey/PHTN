#class 2
#accessing string characters
text = "this is to demonstrate string characters accessing"
print(text [0]) #that will return t in 'this'
print(text [9]) #that will return o in 'to'
print(text[0:10]) #that will return 'this is to'

print(text[-9:-1]) #that will take and return from the last character without the g in this case that is the negative sign for

print("a" in text) #returns true
print("cool" in text) #returns false because it is not mention in text

splittedtext = text.split("s")
print(splittedtext) #that will return it in list of words
print(splittedtext[0]) #this will return 'thi'

#collecting user fullname starting the firstname using 'input ()' function
firstname = input ("insert firstname: ")
surname = input ("insert surname: ")
fullname = firstname + " " + surname # '+'is use for combining strings(i.e text)
print(fullname)

username = fullname.split (" ")
firstname = username[0]
print(username) #that will return it in list of words

#replacing a part of string
text = text.replace("this","that") #replacing 'this' with 'that'
print(text)

text = text.replace("that","basically") #replacing 'that' with 'basically'
print(text) #prints the applied changes that is replacement

uppertext = text.upper() #converts to capital letters
lowertext = text.lower() #converts to small letters
print(uppertext)

uppertext = surname.upper()
print(uppertext) #converts typed surname to capital letters

text2 = "blu"
text3 = "tooth"
print(text2 + text3) #combines blu and tooth

num1 = "99"
num2 = 67
print(f"{num1}{num2}")