#class 3
#using the data structure below
# 1.add new student to the second position
# 2.print second to thr course of the first student
# 3.add the record of the following student to the student_records list:
students_record =[{"name":"juel",
                    "age": 21,
                    "gender":"male",
                    "courses":["csc1","csc2","csc3","csc4"]},
                    
                    {"name":"ali",
                    "age":20,
                    "gender":"male",
                    "courses":["che1","che2","che3","che4"]},
                    
                    {"name":"mary",
                    "age":25,
                    "gender":"female",
                    "courses":["bio1","bio2","bio3","bio4"]},
                    
                    {"name":"mary",
                    "age":28,
                    "gender":"female",
                    "courses":["bio1","bio2","bio3","bio4"]},
                    
                     {"name":"hina",
                    "age":18,
                    "gender":"female",
                    "courses":["gst1","gst2","gst3","gst4"]}]

students_record.insert(1,{"name":"alish",
                    "age":12,
                    "gender":"female",
                    "courses":["gst1","gst2","gst3","gst4"]})
print(students_record)

new_student = [{"name":"juel",
                    "age": 21,
                    "gender":"male",
                    "courses":["csc1","csc2","csc3","csc4"]}]
students_record.append(new_student)
print(students_record [0] ["courses"] [-2])