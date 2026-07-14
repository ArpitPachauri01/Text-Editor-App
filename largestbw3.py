#x,y,z = 50,60,80
#if x>=y and x>=z:
#    print("x is the largest")
#elif y>=x and y>=z:
#    print("y is the largest")
#else:
#    print("z is the  largest")

# largest of two numbers
#a=10
#b=15
#if a>b:
#    print("a is large than b", a)
#else:
#    print("b is large than a", b)

#--Python operators

#a=40
#b=20
#print("subtraction: ",a-b)

# 
#marks =15
#print("Is marks greater than 50?", marks>50)

#- logical oper

#age=19
#citizen=False
#print("eligible to vote ?",age>=18 and citizen==True)

##
#num=10
#num+=5
#print("after +=operator:",num)

##
#n=17
#print("remainder when divided by 5:",n%5)

#floor division operator

#a=2267
#b=17
#print("floor division:",a//b)

##exponent
#base=2
#power=5
#print("2^5=",base**power)

#bitwise AND
#a=5
#b=3
#print("bitwise AND:",a&b)

#
#a=5
#b=3
#print("bitwise OR:",)
# a=2
# b=4
# c=a+b
# print(c)
# print(2+5)


# BUZZ NUMBER :-
# x=int(input("Enter a number: "))
# if(x%7==0):
#     print("buzz-a")
# elif(x%10==7):
#     print("buzz")
# else:
#     print("not buzz")

# if(year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):    
# leap year 
# y=int(input("enter a year: "))
# if(( y % 4 == 0 and y % 100 != 0 ) or ( y % 400 == 0 )):
#     print("leap year")
# else:
#     print("not leap year")5


#A--B , print numbers from A and B .
# A=int(input("Enter value of number a: "))
# B=int(input("Enter value of number b: "))

# n=A
# while(n<=B):
#     print(n )
#     n=n+1

#B--A , print numbers from A and B .
# n=int(input("enter ending point : "))
# m=int(input("enter starting point :"))

# while(n>=m):
#     print(n)
#     n=n-1

# Table of a number
# n=int(input("enter value of n: "))
# m=1
# while(m<=10):
#      print(n*m)
#      m=m+1

# table using for loop
# n=int(input("enter value of n: "))
# for i in range(1,11,1):
#      print(i*n)

# input 2 no. print them from A to half of B .

# l=int(input("Enter a starting number: "))
# m=int(input("enter end point :"))

# l=1
# while(m=m/2):
#     print(l)
#     l=l+1


# 1. Even no. from 1 to 10
# for i in range(2,11,2):
#     print(i,end=" ")

#2.
# for i  in range(0,5):
#     print(i,end="  ")

# 3. Print numbers in reverse order (5 to 1)
# for i in range(5,0,-1):
#     print(i,end=" ")

# 5. Print squares of numbers from 1 to 5
# for i in range(1,5,1):
#     print(i**2)

# 6. Print a message multiple times
# for i in range(5):
#     print("Arpit Pachauri")

#7. Print all odd numbers from 1 to 9
# for i in range(1,10,2):
#     print(i,end=" ")

# 8. Print the multiplication table of 5
# for i in range(5,51,5):
#     print(i,end=" ")

# # ANOTHER WAY
# for i in range(1,11):
#     print(" 5 *" , i , "=" , i*5)

# 9. Print each letter of a word using range
# word = "ARPIT"
# for i in range(len(word)):
#     print(word[i])

# 10. Calculate the sum of first 10 natural numbers
# s=0
# for i in range(1,11):
#     s += i
#     # s=s+i
#     print("Sum: ",s)

# DICTIONARY in python :
# list()
# set()
# tuple()
# dict()

# dict = { 'name':'Arpit','age':'30','course':'python'}
# print(dict)

# dict['age'] = 25
# print(dict)

# d={1:'a',2:'b'  ,3:'c'}
# print(d.keys())
# print(d.values())
#print(d.items())
#print()

# 30/10/25 
# s= " hello world "
# for i in s[: : 1]:
#     print(i)

# for i in range (len(s)):
#     print(i,s[i])

# QUIZ  QUESTION

print("--------QUIZ  QUESTION------")
count = 0
# print("Que.1    What is the capital of india ?")
# print("1 - jaipur")
# print("2 - bhopal")
# print("3 - Delhi")
# print("4 - kanpur")
# x= int(input("enter your choice:"))
# if (x==3):
#     print("good, correct answer")
# else:
#     print("wrong answer")

print("Que.2   who is the Prime Minister of india")
print("1 - Yogi")
print("2 - Rahul")
print("3 - Amit shah")
print("4 - Narendra Modi")
x=int(input("enter your choice:"))

#pm_name = "Narendra Modi"
pm_number = 14

if (x==4):
    print("right answer")
    print(f"MODI is the {pm_number}th and current Prime Minister of India.")
else:
    print("wrong answer")