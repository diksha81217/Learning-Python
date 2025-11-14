#to ask the user to enter names of their 3 favourite movies & store them in a list.

favourite_movies= []
favourite_movies.append(input("Enter movie name: ",))
favourite_movies.append(input("Enter movie name: ",))
favourite_movies.append(input("Enter movie name: ",))
print(favourite_movies)


#to check if a list contains a palindrome of elements.(Hint: use copy()method)
list1= [1,2,1]
list2= [1,2,3]

copy_list1= list1.copy()
copy_list2= list2.copy()
copy_list1.reverse()
copy_list2.reverse()

if(copy_list1==list1):
    print("list is palindrome")
else:
    print("list is not a palindrome")

if(copy_list2==list2):
    print("list is palindrome")
else:
    print("list is not a palindrome")

#to count the number of students with the "A" grade in the following tuple.
Grades=["C","D","A","A","B","B","A"]
print(Grades.count("A"))

#Store the above values in a list & sort them from "A" to "D".
Grades.sort()
print(Grades)

