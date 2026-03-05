#Creating A Function That Will Accept a String Of the Characters In That String
def string(character):
    print(character)
    print(len(character))
string("Morning Everyone")  

#Creating A Function That Will Accept a List Of Numbers And Return The Lowest And Highest Number using index
def list_of_num(number):
    print(number[2])
    print(number[3])
list_of_num([5,17,3,28,16])

#Creating A Function That Will Accept a List Of Numbers And Return The Lowest And Highest Number using min and max
def list_of_num(number):
    print(min(number))
    print(max(number))
list_of_num([5,17,3,28,16])   

##Creating A Function That Will Accept Student With More Than 80 Marks
def top_students(score):
    for name in score:
        if score[name] > 80:
            print(name)
students_score = {
"alice":85,
"bob":72,
"Ali":65,
"Tommy":39,
"Ali":65,
"Charls":83,
"Micheal":88,
"Frank":57,
"Faruq":96,
"Alhassan":49}
top_students(students_score) 
