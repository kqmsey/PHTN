#class 7 task
# List of 10 students in a dictionary with name,age,gender,dept,course,institurion
students_details = [
    {"name":"juel",
    "age": 21,
    "gender":"male",
    "courses":["csc1","csc2","csc3","csc4"],
    "dept.":"computer science",
    "institution":"uniben"},
                
    {"name":"ali",
    "age":20,
    "gender":"male",
    "courses":["che1","che2","che3","che4"],
    "dept.":"chemistry",
    "institution":"unlag"},
                    
    {"name":"mary",
    "age":25,
    "gender":"female",
    "courses":["bio1","bio2","bio3","bio4"],
    "dept.":"biology",
    "institution":"unimaid"},
                    
    {"name":"mary",
    "age":28,
    "gender":"female",
    "courses":["btech1","btech2","btech3","btech4"],
    "dept.":"biotech",
    "institution":"bosu"},
                    
    {"name":"hina",
    "age":18,
    "gender":"female",
    "courses":["gst1","gst2","gst3","gst4"],
    "dept.":"general studies",
    "institution":"rampoly"},
                    
    {"name":"musa",
    "age":29,
    "gender":"male",
    "courses":["phy1","phy2","phy3","phy4"],
    "dept.":"physics",
    "institution":"university of yobe"},
                    
    {"name":"baba",
    "age":38,
    "gender":"male",
    "courses":["swe1","swe2","swe3","swe4"],
    "dept.":"software engineering",
    "institution":"uniport"},
                    
    {"name":"umar",
    "age":19,
    "gender":"male",
    "courses":["med1","med2","med3","med4"],
    "dept.":"medicine",
    "institution":"al-ansar"},
                    
    {"name":"khadija",
    "age":22,
    "gender":"female",
    "courses":["pls1","pls2","pls3","pls4"],
    "dept.":"political science",
    "institution":"cambridge"},
                    
    {"name":"aisha",
    "age":30,
    "gender":"female",
    "courses":["arc","arc2","arc3","arc4"],
    "dept.":"architechture",
    "institution":"marvis"}]

for students in students_details:
    print(students["name"], students["dept."])
