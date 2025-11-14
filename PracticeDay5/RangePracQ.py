#Range

#Syntax
#range(start?,stop,step?)

#way to write range

for el in range(5):
    print(el)

print("\t")

for el in range(1,5):
    print(el)

print("\t")

for el in range(1, 5, 2):
    print(el)

print("\t")

#to print even numbers

for el in range(0,20,2):
    print(el)

print("\t")

#Print numbers from 1 to 100 using for & range()

for i in range(1,101):
    print(i)

print("\t")


#Print numbers from 100 to 1 using for anf range()

for i in range(100,0, -1):
    print(i)


print("\t")

#Print the multiplication table of a number n.

for i in range(1,11):
    print(5*i)

print("\t")

# to find the sum of n nmubers.(using for and range)

n=10
sum=0
for i in range(1,n+1):
    sum+=i
print(sum)



