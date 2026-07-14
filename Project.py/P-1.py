#1
def max_of_three(a,b,c):
    return max(a,b,c)

print(max_of_three(10,25,5))

#2
def is_even(num):
    return num%2==0

print(is_even(7))

#3
def cal_int(p,r,t):
      return (p*r*t)/100

print (cal_int (1000,5,2))

#4 reverse string
def rev_str(text):
     return text[::-1]

print(rev_str("tiprA"))

#5 Sum of a list
def sum_list(numbers):
     return sum(numbers)

print(sum_list([1,2,3,4,5]))

#6 vowel counter

def count_vowel(s):
     vowels = "aeiouAEIOU"
     return sum(1 for char in s if char in vowels)

print(count_vowel(" arpit "))


