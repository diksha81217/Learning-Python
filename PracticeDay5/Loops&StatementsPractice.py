#While Loop
# # Syntax of While Loop
i=1 # initialisation
while i<=5: # while condition:
    print(i) # some work to do
    i+=1 #updation

print("\t")

# For Loop
#Syntax of for loop
list= [1,2,3,4,5,6,7,8,9,10]
for val in list:
    print(val)

print("\t")

#Break and continue
#Break used to trminate the loop when encountered.

i=1 
while i<=5: 
    print(i)
    if(i==3):
        break
    i+=1 

print("\t")

#Continue statement terminates execution in the current iteration & continues execution of the loop with the next iteration.

i=1 
while i<=5: 
    if(i==3):
        i+=1
        continue
    print(i)
    i+=1 
    
print("\t")

#Range 
# Syntax of range
# range(start?,stop,step?)

#pass statment
# it is used as a placeholder for future code.

for el in range(10):
    pass

if 1>5:
    pass

