# 1

# f = open("file.txt")
# data = f.read() 
# print(data)
# f.close()

#2 same can be done using with statement like this: 

with open("myfile.txt","r") as f:
    data = f.read()
#     print(data)

# you don't have to explicitly close file