#class 11
#CLASS CREATION AND OBJECT
class person:
    #class atttributes goes here
    #initializing a class using (__init__())
    def __init__(self,name,age,gender): #the first parameter is for the class (represents the class) not for object instanciation or argument usually (self) is use to avoid confusion
        #initializing a class properties

        #calling the arguments with the self class at first
        #ENCAPSULATION(by using a single underscore_ we achieve an encapsulation)
        #applying encapsulation to (self.name=name)
        self._name=name
        self.age=age
        self.gender=gender

#returning a string
    def __str__(self):
        return f"{self.name}"
    
#defining our method
    def method(self):
        #handle the operation here
        print(f"welcome to my first method class. My name is {self.name},I'm {self.age}")  

#instanciating an object from the class above
student=person("abba","13 yrs","male") #student is an object
staff=person("maina","36 yrs","male") #staff is an object
print(student) #the output is:<'class person'>
print(student.name) #the output is:abba
print(student.age)  #the output is:13 yrs

#defining our method
staff.method() #the output is:welcome to my first method class. My name is maina

#INHERITANCE CREATION
#Inheriting from our parent class(person) to have a child class
class child(person):
    def __init__(self,name,age,gender,staffid): #this has revoke the init function of the parent class
        super().__init__(name,age,gender) #super().__init__ brings back the initfunction of the parent class
        self.staffid=staffid

#method overridig
    def method(self):
        #handle the operation here
        print(f"{self.name} is {self.age}")          

#instanciating an object from the class above (child)
cld1=child("umar","23 yrs","male","56652011")
print(cld1.staffid)

#method overridig
cld1.method()    