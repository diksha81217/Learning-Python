# Create a new file "practice.txt" using python. Add the data in it.
with open("practice.txt","w") as f:
    data=f.write("Hi everyone\nwe are learning File I/O using Java.\nI like programming in Java.")

#Write a new file that replace all occurrences of "Java" with "python" in above file.

with open("practice.txt","r") as f:
    data= f.read()
    
new_data = data.replace("Java","Python")
print(new_data)

with open("practice.txt","w") as f:
    f.write(new_data)

#Write a function to Search  if the word "learning" exists in the file or not.
def check_for_word():
    word = "learning"
    with open("practice.txt","r") as f:
        search = f.read()
        if(word in search):
            print("Found")
        else:
            print("not found")

check_for_word()   

#Write a function to find in which line of the file does the word "learning" occur first.
#Print -1 if word not found.

def check_for_line():
    word = "learning"
    search_line=True
    line_no=1
    with open("practice.txt","r") as f:
        while search_line:
            search_line = f.readline()
            if(word in search_line):
                print(line_no)
                return
            line_no+=1
    return -1

check_for_line()

#From a file containing numbers separated by comma, print the count of even numbers.

with open("practice2.txt","w") as f:
    nums= f.write("55,66,34,42,85,69,76")

with open("practice2.txt","r") as f:
    nums = f.read()
    print(nums)
    num= ""
    for i in range(len(nums)):
        if(nums[i]==","):
            print(int(num))
            num = ""
        else:
            num += nums[i]

#OR
count = 0
with open("practice2.txt","r") as f:
    data = f.read()
    print(data)

    nums = data.split(",")
    for val in nums:
        if(int(val)% 2 == 0):
            count += 1

print(count)
