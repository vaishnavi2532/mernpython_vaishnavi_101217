student_records = [{"name": "ram" , "roll_no" : 12024 , "std" :10},
                  {"name": "shyam" , "roll_no" : 12025 , "std" :10}]

print(student_records)

for value in student_records:
    print(value)

student_records.append({"name" :"ram" , "roll_no" : 12026, "std" : 11})

student_records.pop()

print(student_records)


