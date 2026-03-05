#class 13b/c sanda
#Creating a storage for books and staff OF THE LIBRARY

booksShelves = []
staff = []

#Creating a class for Author and Publisher to hold their details

class Author:
    def __init__(self,title,name):
        self.title = title
        self.name = name

    def __str__(self):
        return f"{self.title} {self.name}"
    

class Publisher:
    def __init__(self,name,year_of_establishment):
        self.name = name
        self.year_of_establishment = year_of_establishment 

    def __str__(self):
        return f"{self.name}"

#Creating a class to hold the details of the book

class Book:
    def __init__(self,title:str,author:Author,publisher:Publisher,serial_number:str):
        self.title = title
        self.author = author
        self.publisher = publisher
        self.serial_number = serial_number 

#Defining a method to add books to the shelves

class BookMethods:
    def add_book(self,book:Book): 
        booksShelves.append(book) 


    #Defining a method to search for a book

    def find_book(self):
        title = input("Enter the title of the book you want to search (or press enter to skip): ")
        author= input("Enter the author of the book you want to search (or press enter to skip): ")
        publisher= input("Enter the publisher of the book you want to search (or press enter to skip):")
        foundBooks = []
        if len(title.strip()) == 0 and len(author.strip())!= 0:
            # find by author name
            for book in booksShelves:
                if book.aithor==author.strip():
                    foundBooks.append(book) 
                    return print(foundBooks)
        elif len(title.strip()) == 0 and len(publisher.strip())!= 0:
            # find by publisher name
            for book in booksShelves:
                if book.publisher==publisher.strip():
                    foundBooks.append(book) 
                    return print(foundBooks)
            # find by title
        elif len(title.strip())!= 0:
            for book in booksShelves:
                if book.title==title.strip():
                    foundBooks.append(book) 
                    return print(foundBooks)
                
    #Mehtod to display all books in the shelf
    def view_books(self):
        for book in booksShelves:
            print(f"{booksShelves.index(book)+1}, Title: {book.title}, Author: {book.author}, Publisher: {book.publisher}, Serial Number: {book.serial_number}")

    #method for deleting a book from the list
    def delete_book(self):
        serial_number = input("Enter the serial number of the book you want to delete: ")
        for book in booksShelves:
            if book.serial_number == serial_number.strip():
                booksShelves.remove(book)
                return print(f"Book with serial number {serial_number} has been deleted.")
            elif book.serial_number != serial_number.strip() and booksShelves[-1] == book:
                print(f"Book with serial number {serial_number} not found.")
                

#Creating a class to hold the details of the user

class User:
    def __init__(self,username,user_id):
        self.username = username
        self.user_id = user_id 


#Defining a class for user operations

class UserOperations:
    def __init__(self):
        self.users = []
        #intantiate the book method class
        self.book_mothods = BookMethods()

    #method to create a user
    def create_user(self,user:User):
        self.users.append(user)
        print(f"{user.username} has been added to the user list successfully.")

    #method  to access books
    def access_books(self):
        username = input("Enter your username: ")
        user_id = input("Enter your user ID: ")
        for user in self.users:
            if user.username == username and user.user_id == user_id:
                #print a welcome message and allow access to books
                self.book_methods.view_books
            elif user.username != username and self.users[-1] == user:
                print("User not found. Invalid username or user ID.") 

#staff oprerations class
class staff:
    #intantiate the book method class
    def __init__(self):
        self.staff_list = [{"username":"admin","password":"admin123", "staff_id":"001"}]
        #intantiate the book method class
        self.book_methods = BookMethods()


    #mothod for staff to register book
    def register_book(self):
        username = input("Enter your staff username: ")
        password = input("Enter your staff password: ")
        for staff in self.staff_list:
            if username==staff["username"] and password==staff["password"]:
                #create a book and add to the book storage
                title = input("Enter the title of the book: ")
                serial_number = input("Enter the serial number of the book: ")
                author_name = input("Enter the name of the author: ")
                author_name_title = input("Enter the title of the author (e.g., Mr., Ms., Dr., etc.): ")
                publisher_name = input("Enter the name of the publisher: ")
                publisher_establishmen_year= input("Enter the year of establishment of the publisher: ")
                #intantiating author
                author=Author(author_name_title,author_name)
                #intantiating publisher
                publisher=Publisher(publisher_name,publisher_establishmen_year)
                #intantiating book
                new_book=Book(title,author,publisher,serial_number)
                #calling the add book method
                self.book_methods.add_book(new_book)
            elif username!=staff["username"] or password!=staff["password"] and staff==self.staff_list[-1]:
                print("Invalid staff logiin credentials.")
    #method to remove book from list
        def remove_book(self):
        #validating staff login credentials
            username = input("Enter your staff username: ")
            password = input("Enter your staff password: ")
            for staff in self.staff_list:
                if username==staff["username"] and password==staff["password"]:
                # call the delete book method
                    self.book_methods.delete_book()
                elif username!=staff["username"] or password!=staff["password"] and staff==self.staff_list[-1]:
                    print("Invalid staff logiin credentials.")

    #method to view all books in the shelf
    def view_books(self):
             #validating staff login credentials
            username = input("Enter your staff username: ")
            password = input("Enter your staff password: ")
            for staff in self.staff_list:
                if username==staff["username"] and password==staff["password"]:
                # call the view book method
                    self.book_methods.view_books()
                elif username!=staff["username"] or password!=staff["password"] and staff==self.staff_list[-1]:
                    print("Invalid staff logiin credentials.")

                    
# App class
class App:
    #instantiate
    def __init__(self):
        self.staff = staff()
        self.user = UserOperations()
        self.books = BookMethods()
    

    def app_menu(self):
        print("welcome to library operations cloned App\what do you want to perform?")
        print("1.Register book as a staff")
        print("2.View all book as a staff")
        print("3.Delete book as a staff")
        print("4.View books as a staff")
        print("5.User Registration ")
        print("6.find book(s) ")

    #method to start the application
    def start_app(self):
        self.app_menu()
        while True:
            user_choice=input("Enter a Number btw 1 & 6:")
            if user_choice=="1":
                self.staff.register_books()
            elif user_choice=="2":
                self.staff.view_books()
            elif user_choice=="3":
                self.staff.remove_books()
            elif user_choice=="4":
                self.user.access_books()
            elif user_choice=="5":
                 username=input("Enter User name: ")
                 userid =input("Enter User id: ")
                 #intantiating a user
                 new_user=User(username,userid)
                 #user registration
                 self.user.create_user(new_user)
            elif user_choice=="6":
                 self.books.find_books()


#create app object
app=App()
app.start_app()