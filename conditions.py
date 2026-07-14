# #11111
# #22222
# #33333
# #44444
# #55555

# #for i in range(1,6):
# #    for j in range(1,6):
# #        print(i,end="")
# #    print() 

 
# # adj = ["red", "big", "tasty"]
# # fruits = ["apple", "banana", "cherry"]

# # for x in adj:
# #   for y in fruits:
# #     print(x,y)

# # x=int(input("enter a number"))
# # if x>18:
# #     print(" right to vote +ve")

# # elif x<18:
# #   print("gen Z ")

# # a = int(input("enter a number"))
# # b = int(input("enter second number"))
# # c=a+b
# # print(c)
# # if c>20:
# #     print("sum is more than 20")
# # else:
# #     print("less than 20")

# # x=int(input("enter a no."))
# # if x%2==0:
# #     print("even")
# # else:
# #     print("odd")

# # # Check the character is vowel or consonant
# # ch=input("enter a character ")
# # if ch=="a"  or ch=="e" or ch=="i" or ch=="o" or ch=="u" or ch=="A" or ch=="E"or ch=="I" or  ch=="O" or ch=="U":
# #     print("vowel")
# # elif((ch>="A" and ch<="Z")or(ch>="a" and ch<="z")):
# #     print("alphabet")

# # marks of 5 subject, cal % and display grades

# # E=int(input("enter marks of english"))
# # H=int(input("enter marks of hindi"))
# # M=int(input("enter marks of maths"))
# # S=int(input("enter marks of sci"))
# # ST=int(input("enter marks of sst"))
# # p=((E+H+M+S+ST)/500)*100
# # if p>=80 and p<=100:
# #     print("GRADE A")
# # elif p>=45 and p<=65:
# #     print("GRADE C")
# # elif p>=65 and p<=80:
# #     print("GRADE B")
# # else:
# #     print("GRADE D")

# # n=int(input("enter a no."))
# # if n==1:
# #     print("monday")
# # elif n==2:
# #     print("tuesday")
# # elif n==3:
# #     print("wednesday")
# # elif n==4:
# #     print("thursday") 
# # elif n==5:
# #     print("friday")
# # elif n==6:
# #     print("saturday")
# # elif n==7:
# #     print("sunday")
# # else:
# #     print("invalid")

# # count total number of notes in given amount
# #amount=int(input("enter a number"))

# # check triangle is equilateral,isoscales and scalen 


# # function ;;
# # 1.square
# # def square(number):
# #     print(number **2)

# # square(5)
 
# # 2. cube
# # def cube(number):
# #     print(number **3)
 
# # cube(2)

# # 3. 
# # def my_function(fname):
# #     print(fname +" " "refrns")

# # my_function(" email ")
# # my_function(" Ph.no ")
# # my_function(" Add   ")


# #4. 
# # multiply functions that multiply number and  string
# # def multi(a1,a2):
# #     return (a1 * a2)

# # #multi(a1,a2)

# # print(multi( 'a' , 5 ))
# # print(multi( "A" , 5 ))
# # print(multi( 6 , 7 ))

# #5;- #create a function & cal. area and circum. given its radius
# # import math
# # def circle_cal(rad):
# #     circumference = 2 * math.pi * rad
# #     area = math.pi * rad ** 2
# #     return  circumference , area
# # a,c = (circle_cal(4) )

# # print("circumference : ",  a , "area:",  c)

# # 6. write a func that greet a user. if no name is provided,
# # it should greet with a default name. 
 
# # def greet(name = "Arpit"):
# #     return "hello ," + name +" !"

# # #print(greet("chai"))
# # print(greet())

# #7 generator function 
# # def even_generator(limit):
# #     for i in range(2,limit+1,2):
# #         print(i)
# # print(even_generator(10))

# #02-10-2025
# # x=5
# # y="john"
# # print(x,y)

# # x="awesome"

# # def myfunc():
# #     x="fantastic"
# #     print("python is "+ x)

# # myfunc()
# # print("python is "+ x)

# # def myfun():
# #     global x
# #     x="fantastic"
# # myfun()
# # print("python is "+ x)

# # nested if-else
# # number = -11
# # if number > 0:
# #     if number % 2 == 0:
# #         print("no. is positive and even")
# #     else:
# #         print("no. is odd ")
# # else:
# #     if number==0:   
# #         print("no. is zero")
# #     else:
# #         print("no. is -ve")

# # check leap year 

# # year=int(input("enter year"))
# # # if(year%400==0) and (year%4==0 or year%100!=0):
# # if(year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
# #     print(year , " is a leap year")
# # else:
# #     print(year ," is not a leap year")

# # string 
# # a='''this is 
# # a multiline 
# # comment'''
# # print(a)

# # a="hello,world!"
# # print(a[11])

# # txt="the best thing in life are free!"
# # if "free" in txt:
# #     print("Yes,free is present.")

# #SLICING 
# # a="HELLO,WORLD!"
# # print(a.replace("H","J"))

# #string
# # slicing 
# # replace
# # upper & lower
# # split
# # a="hello,world"
# # print(a.split("l"))

# # #concatenation
# # a="hello"
# # b="world"
# # c=a+b
# # print(c)

# #Common library in python 
# # import math
# # print(math.floor(-3.5))

# # import math
# # print(math.trunc(2.8))

# # Format string [f-string]
# # age=36
# # txt=f"My name is john,i am {age}"
# # print(txt)

# #Escape 
# #txt="we are the so-called \"viking\" from the north . "
# # txt = "my name is Arpit \"kumar\" Pachauri"
# # print(txt)

# # string methods
# # txt="ARPIT PACHAURI "
# # print(txt.center(30)) 
# # print(txt.center(30,"*"))

# #script mode
# # name=input("enter name :")
# # print(f"hello, {name}")

# #RANGE IN PYTHON 
# #range with one argument:-

# # x=range(10)
# # print(x)
# # print(list(x))

# #range with two arguments:-

# #range (start , stop)
# # x=range (2,10)
# # print(list(x))

# #range with 3 arguments:-

# #range(start,stop,step)
# # x=range(2,21,2)
# # print(list(x))

# # RANGE IN FOR LOOP
# # for i in range (10):
# #     print(i)
# # r=range(10)
# # for i in range(3,10,2):
# #     print(r[i])

# #LENGTH
# # r=range(0,10,2)
# # print(list(r))

# # OOP's in PYTHON
# # Classes and objects 
# # 1.

# # class Car:
# #     def __init__(self, brand , model):
# #         self.brand=brand
# #         self.model=model

# #  my_car = Car("TaTa","safari")
# #  print(my_car.brand)
# #  print(my_car.model)

# #  my_new_car=Car("GMC","denali")
# #  print(my_new_car.brand)
# #  print(my_new_car.model)

# # 2.
# x = "awesome "
# def myfunc():
#     global x
#     x = "fantastic"
#     #print("python is a " + x )

# # myfunc()
# # print("python is " +  x )

# # for i in range(1,6,1):
# #     print(i)

# #  QUIZ QUESTIONS

# print(" Quiz")
# print("where is hathras ?")
# print("1-wP")
# print("2-tp")
# print("3-UP")
# print("4-rP")
# if n==3:
#     print("correct")
# switch

# Print multiple lines 
# print('''twinkle 
# twinkle 
# little 
# star''')

# python text to speech
# For Mac, If you face error related to "pyobjc" when running the `init()` method :
# Install 9.0.1 version of pyobjc : "pip install pyobjc>=9.0.1"

# import pyttsx3
# engine = pyttsx3.init()
# engine.say("My name is arpit Pachauri , persuing MCA from Agra Public" \
# " Group of Istitutions . i am looking for a job" \
# "so i wanna acquire  skills ")
# engine.runAndWait()

# running perfectly 
# type casting
# a = 34.5
# b = int(a)
# t=type(b)
# print(t)

# 
# a = int(input("enter first number :" ))
# b = int(input("enter 2nd  number  :" ))
# print("sum is:", a+b)

# Average of two numbers
# a=int(input("enter first number:"))
# b=int(input("enter Second no. :"))
# print("average is :", (a+b)/2)

# # square 
# a=int(input("enter a no."))
# print("square of the no. is",a**2)

# other slicing string examples
# b="Arpit Pachauri"
# for i in b[0:13:2]:
#     print(i) 
#aptpcar


# STRING FUNCTIONS ::--
#b="arpit Pachauri"
#print(len(b))
#print(b.endswith("ru"))
#print(b.startswith("Ar"))
#print(b.capitalize())

# f[ format ]- string
# name=input("enter your name: ")

# print(f"good morning , {name}")

# name="Arpit is a good boy."

# print(name.find("t"))
#print(name.replace("good","bad"))

#escape character
# line="Dear arpit,\n\tThis is a new beggining,stay motivated,\nThanks"
# print(line)


# list methods :-

#append
#sort
#insert
#reverse
#pop
#remove
#name=["Arpit",245,True,"pachauri"]
# print(name)
# name.append("kumar")
# print(name)
# name.remove(245)
# print(name)
# name.reverse()
# # print(name)
# name.insert(3,"shivam")
# print(name)
# a=[2,34,45,1,33,12]
# a.sort()
# print(a)
#a=(23,54,65,"Tram",True,'SHIV')
# n = a.count(True)
#n=a.index(54)
# 
# print a msg multiple times
# for i in range(1,100):
#     if(i<=100):
#         print(1,"sorry")
#         i+=1

# for i in range(1,101):
#     print(i,"sorry")

# name=["Arpit","aman","naman","aam","banana","om"]
# index_value = name.index("aam")
# print(index_value)

# def avg():
#     a=float(input("enter your number: "))
#     b=int(input("enter your number: "))
#     c=int(input("enter your number: "))

#     average=(a+b+c)/3
#     print(average)

# avg()

#avg()

# def greet(name , ending):
#     print("good Day " + name)  # string concatenation
#     print(ending)
#     return "done"
# #greet()
# #name=input("enter your name: " + name)
# a = greet("arpit","thank you")
# print(a)

# ITERATORS 
# 1.
# my_list = [10, 20, 30]

# iter_obj = iter(my_list)   # Makes an iterator

# print(next(iter_obj))  # 10
# print(next(iter_obj))  # 20
# print(next(iter_obj))  # 30

# # 2.
# num = [2,4,6,8,10]
# it=iter(num)
# print(next(it))
# print(next(it))
# print(next(it))
# print(next(it))
# print(next(it))

# a=8
# try:
#     print(a/2)
# except ArithmeticError:
#     print(a/7)
# finally:
#     print("run")

# x = 10
# type(x)
# id(x)

# str1 = "hello,World"
# substrings = str1.split(",")
# print(substrings)

def multiply(n):
    for i in range (1,11):
        print(f"{n}*{i}={n*i}")

multiply(5)