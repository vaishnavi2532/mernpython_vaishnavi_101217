student = {
    "name": "ram",
    "rollno": 1,
    "standard": 10,
    "marks": 98
}


print(student)

for value in student:
    print(value)


student["marks"] = 85
print("Updated student details:", student)


student["city"] = "Pune"
print("After adding new key:", student)