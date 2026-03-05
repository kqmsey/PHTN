#class10
#TODO_APP
#todo item storage
todo_list=[]
#function to add item to the list
def addItem(name,due_date):
    new_item={
         "name":name,
        "due_date":due_date,
        "status":"pending"
    }
    #adding the new_item to the todo_list
    todo_list.append(new_item)
    print(f"{name} has been added to the list")

#viewItems()
def viewItems():
    if len(todo_list)<0:
        print("No item available. Try and add new item to the list")
        return
    sn=1
    for item in todo_list:
        print(f"{sn}. {item["name"]}-{item["due_date"]}-{item["status"]}") 
        #increasing the sn by 1
        sn+=1

#function to delete list item

def deleteItem(index):
    #deletemthe item
    if index >= len(todo_list):
        print("No item found!")
        return
    del todo_list[index]
    print("One item has been deleted")

#function to edit an item    
def editItem(index):
    item = todo_list[index]
    new_name = input("Enter item new name: ")
    new_due_date = input("Enter new due date: ")
    new_status = input("Enter item status: ")
    #todo_list[index]["name"] = new_name
    #todo_list[index]["due_date"] = new_due_date
    #todo_list[index]["status"] = new_status

    todo_list[index] = {
        "name":new_name,
        "due_date":new_due_date,
        "status":new_status
    }
    print('ONE ITEM HAS BEEN MODIFIED')

def appMenu():
    print("What Operation Do You Want To Perform")
    print("1. Add item to todo list")
    print("2. View item from list")
    print("3. Delete item from list")
    print("4. Edit item")
    #function to start the application
#tabnine|Edit|Test|Fix|Explian|Document

def StartApp():
    print("Welcome My First Todo Application")
    appMenu()
    while True:
        #actions to pperform while a conndition is true include:
        choice=int(input("Enter a number between 1 and 4: "))
        if choice == 1:
            #call the addItem function
            itemName=input("Enter item Name: ")
            due_date=input("Enter item Due Date: ")
            addItem(itemName,due_date)
        elif choice == 3:
            #call the delete item function
            viewItems()
            itemNumber=int(input("Enter item number to be deleted: "))
            deleteItem(itemNumber-1)
        elif choice == 4:
            #edittodo item
            viewItems()
            itemNumber=int(input("Enter item number to be edited: "))
            #call the edit item function
            editItem(itemNumber-1)
        else:
            print("Wrong input!!\n Goodbye")    
  
#calling the StartApp function
StartApp()        