f = open("newfile.txt")

# lines = f.readlines()

# print(lines, type(lines))

# f.close()


# different approach using loop

line = f.readline()
while(line != ""):
    print(line)
    line = f.readline()

f.close()   