# For Loops used for traversing 

# Print the elements of the following list using a loop:

nums = [1,4,9,16,25,36,49,64,81,100]
for val in nums:
    print(val)

print("\t")

#Search for a number x in this tuple using loop:

tup=(1,4,9,16,25,36,49,64,81,100)
for num in tup:
    if(num == 49):
        print(num," found")

print("\t")

# to find the factorial of first n numbers.(using for)

n=5
fact=1
for i in range(1,n+1):
    fact*=i
print("factorial of ",n,"= ",fact)

    