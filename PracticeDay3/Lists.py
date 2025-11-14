#list 

marks= [56,67,90,58,40]
print(marks)
print(len(marks))
print(type(marks))
print(marks[0])

#lists are mutable
student= ["Diksha", 24, "Mhow"]
print(student)
student[0] = "Kavya"
print(student)

#Slicing in list

print(marks[1:5])
# Negative Slicing
print(marks[-4:-1])

#Methods in list

list= [2,6,5,8,4,9]

list.append(3)
print(list)

list.sort()
print(list)

list.sort(reverse=True)
print(list)

list.reverse()
print(list)

list.insert(4,1)
print(list)

list.remove(8)
print(list)

list.pop(2)
print(list)