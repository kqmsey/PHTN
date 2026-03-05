#class 6
#a. Conditional Statements
#1. if statement
#syntax:
a=10
#if a > 5:
# print(f"welcome to my first if statment.\n Yes {a} is greater than 5")
 #other code continues with the same indentation

#elif a==10:
# print(f"welcome to my first elif statment.\n Yes {a} is equal to 10")

#else:
# print("this is running from the else statement. this means no above to 10")


# Nested Conditional Statements
age=18
#age=int(input("insert your age: "))
if age >=18:
    #code block for this condition
    if age <= 30:
        print("You are welcome to your first stage of adulthood nested condition")
        #same amount of indentation space continues
    elif age >30 and age <50:
        print("You are welcome to your second stage of adulthood nested condition")
    else:
        print("You are an elder person") 
else:
    if age <18 and age>=10:
        print("You are in your last stage of childhood")    
    else:
        print("You are still a child")               


# Match/Switch Statement 
#match age:
    #case 18:
        #code block goes here
        #print("Congrates,you are of age")
    #case 20:
        #print("Congrates,you are getting higher age")    
    #case _:
        #print(f"You are {age} years old")    


#match True:
    #case True if age>17 and age<31:
        #code block goes here
        print("Congrates,you are of age")
    #case True if age>30 and age<50:
        print("Congrates,you are getting higher age") 
    #case True if age>=50:
        print("Welcome to elderly phase of life")
    #case _:
        print(f"You are {age} years old")    


#Jump Statement
if a<19:
    #pass
    print(f"Yes {a} is less than 19")
    