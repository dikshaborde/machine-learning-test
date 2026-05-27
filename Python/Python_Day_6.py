# Functions - Reusable block of a code
from numbers import Number

# def function_name(Parameters):
#     Function_Body
#
# function_name(Variables)

# print("Newgen")
# print("Newgen")
# print("Newgen")

# def x():
#     print("Newgen")
#
# x()
# x()
# x()

# def add():
#     a = 12
#     b = 13
#     print(a+b)
#
# add()

# def add(a,b):
#     print(a+b)
#
# add(2,3)
# add(22,34)
# add(34,56)
#
# def square1(x):
#     return x*x
#
# print(square1(9))
#
# def square2(x):
#     print(x*x)
#
# square2(9)
#
# double = square1(9) ** 2
# print(double)

# Recursive Functions
# def fact(n):
#     if n == 0 or n ==1:
#         return 1
#     else:
#         return n*fact(n-1)
#
# print(fact(5))

# Lambda Function
# lambda arument: Expressions
# square = lambda x: x*x
# print(square(5))

# add_lambda = lambda x,y: x+y
# print(add_lambda(2,3))

# nums = [1,2,3,4,5]
# square = list(map(lambda x: x**2, nums))
# evens = list(filter(lambda x: x%2 == 0, nums))
#
# print(square,evens)

# Local Variable and Global variable
# a = 50
# def abc():
#     global a
#     a = 40
#     return a
#
# print(a)
# print(abc())

# counter = 0
#
# def abc():
#     global counter
#     counter += 1
# abc()
# print(counter)


# Palindrome String
# 12321, nitin,level
# str = input("Enter a String or a Number")
# if str == str[::-1]:
#     print("Palindrome")
# else:
#     print("Not a Palindrome")

# Check if the number is prime or not
# num = int(input("Enter a Number: "))
# if num> 1:
#     for i in range (2,num):
#         if num % 2==0:
#             print(num, " is not a prime number")
#             break
#     else:
#         print(num," is a prime number")
# else:
#     print(num," is not a prime number")

# Fibonacci Series
# num = int(input("Enter how many terms you want in a fibonacci series: "))
# a, b = 0,1
# for i in range(num):
#     print(a, end = " ")
#     a, b= b , a+ b

# Largest from 3 Numbers
# x = int(input("Enter a First Number: "))
# y = int(input("Enter a Second Number: "))
# z = int(input("Enter a Third Number: "))
# if x >= y and x >= z:
#     large = x
# elif y >= z:
#     large = y
# else:
#     large = z
# print("Largest Number is: ", large)

# def large(x,y,z):
#     return max(x,y,z)
#
# print(large(10,12,17))

# Count of Vowels
# str = input("Enter a String: ")
# vowel = "aeiouAEIOU"
# count = 0
# for i in str:
#     if i in vowel:
#         count += 1
# print(count)

# Sum of Digits in a Number
# 123 = 6
# num = int(input("Enter a Number: "))
# sum = 0
# while num > 0:
#     sum = sum + num%10
#     num //= 10
# print(sum)

# Anagrams
# throw - worth, sing - sign, heart - earth
# def is_anagram(a,b):
#     return sorted(a) == sorted(b)
# print(is_anagram("heart","earth"))

# Armstrong Number




















