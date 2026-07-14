##1.praticing funtions
# write a program using function to find average of three numbers 

# def avg():
#     a=int(input("Enter a number ;"))
#     b=int(input("Enter a number ;"))
#     c=int(input("Enter a number ;"))

#     average = (a+b+c)/3
#     print(average)            # funtion definition 

# avg()   # function call


##2. write a program using function to greet user 

# def greet (name,ending):
#     #name=input("enter your name:")
#     print("hello, "+ name)
#     print(ending)
# greet("abc","thanks")


## 3 factorial of a number
# def factorial (n):
#     if(n==1 or n==0):
#         return 1
#     return n*factorial(n-1)

# n=int(input("enter a number:"))
# print(f"the factorial of this number is: {factorial(n)}")


# # 4 PUF to find greatest of 3 numbers
# def largest(a,b,c):
#     if(a>b and a>c):
#         return a
#     elif(b>a and b>c):
#         return b
#     elif(c>a and c>a):
#         return c
# a=1
# b=5
# c=3
# print(f"so {largest (a,b,c)} is largest bw three")


## 5 convert temp C TO F
# def f_to_c():
#     return 5*(f-32)/9

# f=int(input("enter temp in f:"))
# c=f_to_c(f)

# print(f"the temp is :{f_to_c} ")

# f_to_c()


##6 write recursive function to cal sum of 
# first n natural no::---
# def sum(n):
#     if(n==1):
#         return 1
#     return sum(n-1)+n 

# print(sum(5))


##7 WAPF to print first n lines of pattern for n=3
## ***
## **
## *   

# def pattern(n):
#     #for n in range(1,4):
#         if (n==0):
#             return 
#         print("*"*n)
#         pattern(n-1)
# pattern(3)

# WAPF to convert inches to cms.
# def inch_to_cms(inch):
#     return inch*2.54
# n=int(input("Enter value in inches"))
# print(f"The current value in cms is {inch_to_cms(n)}")


##8 WAPF print multiplication table of a given no.
# def mul(n):
#     for i in range(1,11):
#         print(f"{n}*{i}={n*i}") 
# mul(5)


## 9 WAPF to remove a given word from a list 
# def rem(l,word):
#     for item in l:
#         l.remove(word)
#         return l

# l=["aman","dhani","rohan","an"]
# print(rem(l,"an"))

# FINISH


#print((not(2!=3) and True) or (False and True))
#print(round(4.58394,2))
#divmod(x,y)
#print(isinstance(1.0,(int,float)))

## power function
# def pow(x,y,z):
#     return (x**y)% z
# # x=2
# # y=3
# # z=3
# a=pow(2,3,3)
# print(a)


#square of a number 
# def square (n):
#     return n*n

# n=(int(input("enter a number: ")))
# a=square(n)
# print(a)