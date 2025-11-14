# Dictionary

info={
    "name":"Diksha",
    "age":24,
    "marks":90.4,
    "is_adult":"True",
    "subjects":["Python","Java"],
    "topics": ("dict","set")
}

print(type(info))
print(info["name"])
print(info["age"])

info["gender"]="female"
info["marks"]=89.5

print(info)

#we can create empty dictionary also 
null_dict = ()
print(null_dict)

# Nested Dictionaries- we can make nested dictionaries

student= {
    "name" : "Mahi",
    "class": "5th",
    "subjects": ["English","Hindi","Maths","EVS"],
    "marks": {"English":95, "Hindi":98, "Maths":95,"EVS":90}
    }

print(student)
print(student["subjects"])
print(student["marks"]["Maths"])

# Dictionary methods

print(student.keys())
print(student.values())
print(student.items())
print(student.get("subjects"))
student.update({"city":"Mhow"})
print(student)