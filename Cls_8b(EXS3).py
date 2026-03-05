#class 8
#creating a function that will accept a string and print the number of characters of the sting
#using lenth function
def string(num_of_str_char):
    print(len(num_of_str_char))
string("welcome to python function class")


for score in students_scores:
        if score > 80:
            print(score)
students_scores = {"name":"Ali","score":65},{"name":"Tommy","score":39},{"name":"Charls","score":83},{"name":"Micheal","score":88},{"name":"Frank","score":57},{"name":"Faruq","score":96}         
students_detail(students_scores)


def top_students(score):
    for name in score:
        if score[name] > 80:
            print(name)
students_score = {"alice":85,"bob":72,"charle":90}
top_students(students_score)                 

def students_detail(score):
    for name in score:
        if score[name] > 80:
            print(name) 
students_score = {"Ali":65,"Tommy":39,"Charls":83,"Micheal":88,"Frank":57,"Faruq":96}
students_detail(students_score)