import os
f = open("textfile.txt","r")
data = f.read() # to read data
print(data)
print(type(data)) #to know type of data
print(f.readline(1)) # to read one line at a time
f.close() #to close file

h= open("sample.txt","a")
h.write("this is a new file that I've created and now and I'm writing into it.")
h.close()

with open("sample.txt","r") as g:
    data = g.read()
    print(data)

with open("sample.txt","w") as g:
    g.write("new data")

os.remove("sample.txt")
