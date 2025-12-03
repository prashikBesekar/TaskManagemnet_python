# student = {
#    " name ": "prashik",
#     "age ": 24,
#     "course" : "B-tech"
# }

# print(student)

student = {
"roll_no":101,
"name" : "Prashik",
"course":"B-tech",
"marks":[70,80,96],
"passed": True
}

for key in student:
    print(key ,":",student[key])
        
del student['course']
student['name'] = "ASHOK"
student['age'] = 25
print(student['name'])
print(student['marks'])