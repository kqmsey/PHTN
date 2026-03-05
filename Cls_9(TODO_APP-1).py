#class 9
#todo ITEM STORAGE
todo_list = []
#FUNCTION TO ADD ITEM TO THE TODO_LIST ABOVE
def addItem(name, due_date,):
    new_item = {
        'NAME':name,
        'DUE_DATE':due_date,
        'STATUS': 'PENDING'
    }
    #ADDING THE NEW ITEM TO THE LIST
    todo_list.append(new_item)
    print(f"{name} NAME HAS BEEN ADDED TO THE LIST.")

#FUNCTION TO VIEW THE LIST ITEM
def viewItems():
    for item in todo_list:
        print(f'{item['NAME']}-{item['DUE_DATE']}-{item['STATUS']}')
#viewItem()

#FUNCTION TO DELETE LIST
def deleteItem(index):
    #DELETING THE ITEM
    del todo_list[index]
    print('ONE ITEM HAS BEEN DELETED')

#FUNCTION TO EDIT LIST
def  editItem(index):
    item = todo_list[index]
    new_name = input('ENTER ITEM NEW NAME: ')
    new_due_date = input('ENTER NEW DUE_DATE: ')
    new_status = input('ENTER ITEM STATUS: ')
    
    todo_list[index]['NAME'] = new_name
    todo_list[index]['DUE_DATE'] = new_due_date
    todo_list[index]['STATUS'] = new_status

    print('ONE ITEM HAS BEEN MODIFIED')