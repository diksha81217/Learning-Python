#recursive function
def show(n):
    if(n==0):  #base case
        return
    print(n)
    show(n-1)

show(5)

# to find factorial using recursion

def fact(n):
    if(n==0 or n==1):
        return 1
    else:
        return n * fact(n-1)
    
print(fact(5))

#write a recursive function to calculate the sum of first n natural numbers.

def cal_sum(n):
    if(n==0):
        return 1
    else:
        return n + cal_sum(n-1)
    
print(cal_sum(0))

#Write a recursive function to print all elements in a list.(Hint: use list & index as parameters)

def print_list(list, index=0):
    if(index== len(list)):
        return
    print(list[index])
    print_list(list, index+1)

chocolates= ["Dairy milk","Bournville","Snikkers","Munch","Ferrero"]
print(print_list(chocolates))
