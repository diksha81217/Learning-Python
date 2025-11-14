#String
string1= "This is a String."
string2= ' hello world'
string3= """this is a string.\nand we are learning how to use it."""
print(string3)

#Concatenation 
str="Diksha"
str2="Chouhan"
print(str+str2)
#length of string
print(len(str), len(str2), len(str+str2))

#Indexing
print(str[0])
print(str[4])
#str[0]="D" #not allowed

#Slicing
print(str[1:5])
print(str[:len(str)]) #[0:5]
print(str[0:]) #[1:len(str)]

#Negative indexing
print(str[-3:-1])

#string functions
str="i am studying python currently."
print(str.endswith("tly."))
print(str.capitalize())
print(str.replace("y","n"))
print(str.find("currently"))
print(str.count("python"))


