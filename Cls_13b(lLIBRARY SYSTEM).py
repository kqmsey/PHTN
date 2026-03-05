#class 13b
booksShelves=[]
staff=[]

#Creating a class for the author of the Book
class Author:
    def __init__(self,title,name):
        self.title=title
        self.name=name

    def __str__(self):
        return f"{self.title} {self.name}"

#Creating a class for the publisher of the Book
class Publisher:
    def __init__(self,name,year_of_establishment):
        self.name=name
        self.year_of_establishment=year_of_establishment

    def __str__(self):
        return f"{self.name}"

#Creating a class for the Book itself
class Book:
    def __init__(self,title:str,author:Author,publisher:Publisher,serial_number:str):
        self.title=title
        self.author=author
        self.publisher=publisher
        self.serial_number=serial_number

class BookMethods:
    def add_book(self,book:Book):
        #adding the book item to the booksSheives list
        booksShelves.append(book)

        #method to search for book
    def find_book(self):
        title=input("Enter the book title(or press to skip) ")
        author=input("Enter the book author(or press to skip) ")
        publisher=input("Enter the book publisher(or press to skip) ")
        foundBooks=[]
        if len(title.strip())==0 and len(author.strip())!=0:
            #find book using author name(this will return if the title is empty)
            for book in booksShelves:
                if book.author==author.strip():
                    foundBooks.append(book)
                    return print(foundBooks)

        elif len(title.strip())==0 and len(publisher.strip())!=0: #!= means not equal to while == is equal to
            #find book using publisher
            for book in booksShelves:
                if book.publisher==publisher.strip():
                    foundBooks.append(book)
                    return print(foundBooks)
                
        elif len(title.strip())!=0:
            #find book using title
            for book in booksShelves:
                if book.title==title.strip():
                    foundBooks.append(book)
                    return print(foundBooks)
                
    #method toview all books in the the store
    def view_books(self):
        for book in booksShelves:
            print(f"{booksShelves.index(book)+1}. Title: {book.title} - Author: {book.author} - Publisher: {book.publisher} - Serial-Number: {book.serial_number}")
    #method to delete book from the list
    def delete_book(self):
        serial_number=input("Enter Book Serial-Number")
        for book in booksShelves:
            if book.serial_number==serial_number.strip():
                booksShelves.remove(book)
                print(f"Book with serial number: {serial_number} Has Been Deleted.")
            elif book.serial_number !=serial_number and booksShelves[-1]:
                print(f"No book found with this Serial-Number: {serial_number}")

#Creating class for user
class User:
    def __init__(self,username,user_id):
        self.username=username
        self.user_id=user_id

#Creating class for user operation
class User_operation:
    def __init__(self):
        self.users=[]

    #method for creatind user
    def craete_user(self,user:User):
        self.users.append(user)
        print(f"{user.username} Has Been Addad To The User List")

    #method to access book(s)
    def access_book(self):
        username=input("Enter username: ")
        user_id=input("Enter user_id: ")
        for user in self.users:
            if user.name==username and user.user_id==user_id:
                #print a welcome message and allow access to books
                pass

            elif user.name!=user and self.users[-1]==user:
                print("Incorrect user name entered")