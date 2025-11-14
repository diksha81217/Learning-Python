#Print Function
print("Hello This is Diksha Chouhan here\nAnd this is my fisrt program in python.")
#intialization variables
age=24
name="Diksha"
percentage=90.0

#Print type of variables
print(type(name))
print(type(age))
print(type(percentage))

#Assigning Values to variables and print them
a= 10
b= 30
sum= a+b
print("Sum of", a, " and ",b," is: ",sum)

#Relational Operators
print(a==b)
print(a!=b)
print(a>=b)
print(a<=b)
print(a>b)
print(a<b)

#Assignment Operators
num= 10
num += 10  #10+10 =>20
print("num :", num)


#Logical operators
print(not False)
print(not True)
print(not (a>b))

val1= a==b
val2= a>b
print(val1 and val2)

print(val1 or val2)

#type conversion 
a= int(5.7)
b= 4.5
print(type(a))
print(a+b)

#taking Input
name= input("Enter your Name: ")
print("Welcome ", name)