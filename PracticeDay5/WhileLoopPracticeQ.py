# While Loop used for iteration and updation
# while condition:
      #some work
      #updation

#Print numbers from 1 to 100

i = 1
while i<=100:
    print(i)
    i+=1

print("\t")

#Print numbers from 100 to 1

i = 100
while i>=1:
    print(i)
    i-=1

print("\t")

#Print the multiplication table of a number n.

i=1
n=5
while i<=10:
    multiple= n*i
    print(n," * ",i ,"= ",multiple)
    i+=1

print("\t")

#Print the elements of the following list using a loop:
#[1,4,9,16,25,36,49,64,81,100]

nums=[1,4,9,16,25,36,49,64,81,100]
i=0
while i< len(nums):
    print(nums[i])
    i+=1

print("\t")

#Search for a number x in this tuple using loop:

squares=(1,4,9,16,25,36,49,64,81,100)
x=16
i=0
while i< len(squares):
    if(squares[i]==x):
        print("Found at index ",i)
    i+=1

print("\t")

# to find the sum of n nmubers.(using while)

n = 10
sum = 0
i = 0
while i<=n:
    sum+=i
    i+=1
print("Sum of ",n,"= ",sum)

print("\t")

# to find the factorial of first n numbers.(using while loop)

n=5
fact=1
i=1
while i<=n:
    fact*=i
    i+=1
print("factorial of ",n,"= ",fact)


