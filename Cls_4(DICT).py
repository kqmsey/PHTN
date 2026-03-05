#class 4
person = {"name":"juel",
"age": 21,
"gender":"male",
}
#print(person)

#adding new item to person above by adding new key and assign;
person["DOB"] = 2024-7-27
#print(person)

#adding new item to person above by using dict.update();
person.update({"skin_colour":"DARK"})
#print(person)

#removing item(age) from a dictionary by using dict.pop();
person.pop("age")
#print(person)

#removing item(age) from a dictionary by using dict.popitem(last item) which is skin colour in this case;
person.popitem()
#print(person)

#delete gender from the person dict above;
del person ["gender"]
print(person)

#delete the whole person using del statement;
del person
#print(person)

#removing all person dict items;
#person.clear()
#print(person)

#having a dictionary inside a dictionary;
courses = {
    "computer science":{
        "course1":{"name":"computer1","code":"CSC1"},
        "coures2":{"name":"computer2","code":"CSC2"}
        },
    "Engineering":{
        "course1":{"name":"Engineering1","code":"ENG1"},
        "coures2":{"name":"Engineering2","code":"ENG2"}
    
    }                   
}
#print(courses)
#print(courses ["computer science"]["course1"]["name"])

#addinng new course to engineering courses;
#courses.update({"coures3":{"name":"Engineering3","code":"ENG3"}})
courses["coures3"] = {"name":"Engineering3","code":"ENG3"}
print(courses)