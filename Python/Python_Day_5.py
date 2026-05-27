#String Manupulation functions:
# a = "Happy Diwali"
# print(a)

# print(len(a))
# print(a.count("p"))
# print(a.upper())
# print(a.lower())
# print(a.capitalize())
# print(a.title())
# print(a.index("y"))
# print(a.index("a",2,12))
# print(a.find("y"))
# print(a.center(40))
# print(a.strip())
# print(a.replace("Diwali","Birthday"))
# print(a.split())
# b = "  abc...****  "
# print(b.strip(".,*, "))
# print(b.split(","))
# print(a.startswith("H"))
# print(a.endswith("i"))
# print(a[6:])

# c = "Abc"

# print(c.isalpha())
# print(c.isalnum())
# print(c.isdigit())
# print(c.isdecimal())
# print(c.isupper())
# print(c.islower())
# print(c.istitle())

# List - Mutable, Ordered, writtten inside the square bracket seperated by comma
players = ["Rohit","virat","Sachin","Shreyas"]
# print(players)
# print(type(players))
# print(players[-1])

# p = ["Rohit","virat",["Sachin","Shreyas",[1,2,3,4,["A","B"]]]]

# print(p[2][2][4][1])

# for i in players:
#     print(i)

# print(len(players))
# print(players.count("Shreyas"))
# print(players.append("Jaspreet"))
# print(players)
# print(players.insert(3,"Shubhman"))
# print(players)
# print(players.pop(3))
# print(players)
# p_copy = players.copy()
# print(p_copy)
# print(players.index("Sachin"))

# p1 = ["Rohit","virat","Sachin","Shreyas"]
# p2 = ["Jaspreet","Arshdeep","Kuldeep"]

# print(p1.extend(p2))
# print(p1)
# print(p1.reverse())
# print(p1)
# print(p1.sort())
# print(p1)
# print(p2.clear())
# print(p2)
# p1[0],p1[2] = p1[2],p1[0]
# print(p1)

# Tuples - Immutable, Ordered, ()
p1 = ("Rohit","virat","Sachin","Shreyas")
# print(p1)
# print(type(p1))

# print(p1[1:])

# for i in p1:
#     print(i)

# for i in range(len(p1)):
#     print(p1[i])

# p1 = list(p1)
# print(p1)
# print(type(p1))
#
# p1 = tuple(p1)
# print(p1)
# print(type(p1))

# Dictionaries - Data in Key and Value Pair, {}
# employee = {"Name": "Sangram","Age": 27,"Gender" : "M", "Dept":"DA","Salary":1000}
# print(employee)
# print(type(employee))
# print(employee["Dept"])
# print(employee["Age"])
# for i in employee:
#     print(i)"Prajakta"
# for i in employee:
#     print(employee[i])
# print(employee.keys())
# for i in employee.keys():
#     print(i)
# print(employee.values())
# for i in employee.values():
#     print(i)
# print(employee.items())


# employee = {2:{"Name": "Sangram","Age": 27,"Gender" : "M", "Dept":"DA","Salary":1000},
# 1:{"Name": ,"Age": 32,"Gender" : "F", "Dept":"QA","Salary":1500},
# 3:{"Name": "Sachin","Age": 29,"Gender" : "M", "Dept":"JD","Salary":2000}}

# print(employee)
# print(employee[3]["Age"])
# print(sorted(employee.keys()))

# x = {}
# for i in range (1,11):
#     x[i] = i**3
# print(x)

# Sets - Mutable, Unordered, Unique, {}
p = {"Rohit","virat","Sachin","Shreyas"}
# print(type(p))
# for i in p:
#     print(i)
# print(p.add("jaspreet"))
# print(p)
# p.pop()
# print(p)
# p.remove("Shreyas")
# print(p)
# p.discard("Sachin")
# print(p)
# p = tuple(p)
# print(p)

a = {"Rohit","Virat","Gill","jadeja"}
b = {"Jaspreet","jadeja","Siraj"}
c = {"Virat","Jaspreet","Rohit","yashaswi"}
d = {"Rohit","Virat"}

# print(b.issubset(a))
# print(a.issuperset(d))
# print(b.isdisjoint(c))
# print(a.union(b))
# print(a.intersection(d))
# print(a.difference(b))
# print(a.symmetric_difference(b))




