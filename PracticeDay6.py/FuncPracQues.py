#To print the length of a list.(list is the parameter)

cities = ["goa", "mumbai","chennai","indore","bhopal"]
heroes = ["thor","ironman","captain america","shaktiman"]

def print_len(list):
    print(len(list))

print_len(cities)
print_len(heroes)

print("\t")

# to print the elements of a list in a single line.(list is the parameter)

def print_list(list):
    for item in list:
        print(item, end=" ")

print_list(cities)
print_list(heroes)

print("\t")

# to find the factorial of n(n id the parameter)

def find_factorial(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    print(fact)

find_factorial(5)

# to convert USD to INR

def USDtoINR(usd_val):
    inr_val=usd_val*88.75
    print(usd_val, "USD =", inr_val,"INR")

USDtoINR(5)

#to check num is odd or even

def OddEven(num):
    if(num%2==0):
        print(num," is even")
    else:
        print(num," is odd")

OddEven(6)
OddEven(7)