#Store following word meanings in a python dictionary:
word_meanings= {"table":{"a peice of furniture","list of facts and figures"},
                "cat": "a small animal"}
print(word_meanings)

#You are given a list of subjects for students. Assume one classroom is required for 1 subject. How many classrooms are needed by all students.

subjects= {"python", "java", "C++", "python", "javascript", "java", "python", "java", "C++", "C"}
classroom= len(subjects)
print(classroom)

#to enter marks of 3 subjects from the user and store them in a dictionary. Start with an empty dictionary & add one by one. Use subject name as key & marks as value,
marks={}
marks.update({"Physics":input("Enter marks of Physics: ",),"Chemistry":input("Enter marks of Chemistry: ",),"Maths":input("Enter marks of Maths: ",)})
print(marks)

#Figure out a way to store 9 & 9.0 as separate values in the set.

numbers= {1,4,5,9,"9.0"}
print(numbers)
