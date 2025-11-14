# check grades through conditional statements

marks= int(input("Enter the marks: ",))

if(marks >= 90):
    print("A")
elif(marks<90 and marks>=80):
    print("B")
elif(marks<80 and marks>=70):
    print("C")
elif(marks<70 and marks>=30):
    print("D")
else:
    print("fail")

# check even odd numbers

num= int(input("enter a number: ",))
if(num % 2== 0):
    print(num,"is even number")
else:
    print(num,"is odd number")

#to find the greatest of 3 numbers entered by the user.
num1 = int(input("enter 1st number: ",))
num2 = int(input("enter 2nd number: ",))
num3 = int(input("enter 3rd number: ",))

if(num1>=num2 and num1>=num3):
    print(num1,": 1st number is greatest")
elif(num2>=num3):
    print(num2,": 2nd number is greatest")
else:
    print(num3, ": 3rd number is greatest")

# check given number is multiple of 7
number = int(input("enter a number: ",))
if(number%7==0):
    print("Yes, ",number," is a multiple of 7.")
else:
    print("No, ",number," is not a multiple of 7.")