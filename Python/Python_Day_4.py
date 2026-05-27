# Loops - Execute the code repeatedley, For Loop, While Loop
# For Loop - Use when the number of iterations are Known
# for <Variable name> in range(starting point, ending point,step/gap):
#     print(variable)
# for i in range(1,10):
#     print(i)
from errno import ELOOP

# for i in range(0,5):
#     print(i)

# for i in range(0,11,2):
#     print(i)

# num = int(input("Enter a number"))
# for i in range(1,11):
#     print(num, "x", i, "=", num*i)

# for i in range (1,5):
#     print("Newgen")

# city = ["Pune","Mumbai", "Kolhapur","Solapur"]
# for i in city:
#     print(i)

# for ch in "Sangram":
#     print(ch)

# While Loop - It will execute till the condition is True
# while <Condition>:
#     <Body>
#     <Increament>

# i = 1
# while i <= 10:
#     print(i)
#     i = i + 1

# num = int(input("Enter a number"))
# i = 1
# while i <= 10:
#     print(num*i)
#     i += 1

# While True: Infinite Loop...To Stop this we need to give the Break Statement
# while True:
#     print("Newgen")

# while True:
#     num1 = int(input("Enter the first number:"))
#     num2 = int(input("Enter the second number:"))
#     sum = num1 + num2
#     print("Sum of two number is",sum)
#     repeat = input("Do you want to repeat?:")
#     if repeat == "no":
#         break

# Nested Loop
# for j in range(1,4):
#     for i in range(1,11):
#         print(i, end = " ")
#     print()
#
# for j in range(1,5):
#     for i in range(1,j+1):
#         print("*", end = " ")
#     print()

# Loops with the Conditional statements
# num = [1,2,3,4,5,6,7,8]
# for i in num:
#     if i == 4:
#         print("Found 4")
#         break
# else:
#     print("4 not found")
#
# for i in range(1,8):
#     if i ==7:
#         print("yayy!, its Sunday!!!")
#     else:
#         print(i)

# sum = 0
# for i in range(0,101,2):
#     sum = sum + i
# print(sum)

# i = 1
# sum = 0
# while i <= 40:
#     sum = sum + i
#     i = i +2
# print(sum)

# Break : It will destroy the loop at certain condition and come out of loop
# Continue: If i want to skip some particular conditions

# for i in range(1,15):
#     if i == 7:
#         break
#     else:
#         print(i)

# for i in range(1,15):
#     if i == 7:
#         continue
#     else:
#         print(i)

# Supermarket Billing System:

while True:
    name = input("Enter a Customer Name: ")
    total = 0
    while True:
        print("Enter the Quantity and Amount")
        Quantity = int(input("enter the Quantity: "))
        Amount = int(input("enter the Amount: "))
        total += Quantity*Amount
        repeat = input("Do you want to add more items?: (yes/no) ")
        if repeat == "no":
            break
    print("-" * 40)
    print("Name: ", name)
    print("Amount to be Paid: ", total)
    print("-" * 40)
    print("*********************Happy Shopping*********************")
    repeat_1 = input("Do you want to go to the next customer?(yes/no) ")
    if repeat_1 == "no":
        break






























