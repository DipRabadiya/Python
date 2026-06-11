
print("Hello Everyone\nI'm \"Dip Rabadiya\"")
print("Heyy",6,7, sep="~", end="009\n")

a = 1
b = True
c = "Dip"
d = None
e = 1.1
f = complex(8+2)
print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))
print(type(f))

list = [1,2, [4,5],["Apple", "Banana"]]
print(list)

tuple = (1,2)
print(tuple)

dict = {"name":"Dip", "age":23}
print(dict)

print(5+6)
print(15-6)
print(15*6)
print(15/6)
print(15//6)
print(15%6)
print(15**6)

g = "1"
h = "2"
print(int(g) + int(h))

i = input("Enter your name: ")
print("My name is ",i)

x = input("Enter first number: ")
y = input("Enter second number: ")
print(x+y)
print(int(x)+int(y))

name = "Dip,Maheshbhai,Rabadiya"
print(name[0])


apple = '''He said,
Hi Dip Rabadiya,
I am good
"I want to eat an apple'''
print(apple)

for character in name:
   print(character)

print(name[0:8])
print(len(name))

nm = "!!Harry!! !!Dip Rabadiya!! !Harry!"
#print(nm[-4:-2])

print(len(nm))
print(nm.upper())
print(nm.lower())
print(nm.strip("!"))
print(nm.rstrip("!"))
print(nm.lstrip("!"))

print(nm.replace("Harry","Dip Rabadiya"))

print(nm.split(" "))

blogHeading = "introduction tO js"
print(blogHeading.capitalize())

str1 = "Welcome to the console!!!"
print(len(str1))
print(len(str1.center(25)))
print(nm.count("Harry"))

print(str1.endswith("!!!"))
print(str1.endswith("to", 4,10))
print(str1.find("to"))

print(str1.isalnum())

str2 = "Welcome0"
print(str2.isalpha())

s = int(input("Enter your age: "))
print(s)

if s > 18:
    print("You are old enough")
elif s == 18:
    print("You are 18 year young")
else:
    print("You are underage")

import time

t = time.strftime("%H:%M:%S")
hour = int(time.strftime("%H"))
hour = int(input("Enter Hour"))
print(hour)

if hour >= 0 and hour < 12:
    print("Good Morning")
elif hour >= 12 and hour < 17:
    print("Good Afternoon")
elif hour >= 17 and hour < 20:
    print("Good Evening")
else:
    print("Good Night")

x = int(input("Enter a number: "))
match x:
    case 0:
        print("x is zero")
    case 4 if x % 2 == 0:
        print("case is 4")
    case _:
        print("x")

myname = "DipRabadiya"
for  i in myname:
    print(i)
    if i == "p":
        print(" ")

colors = ["red", "green", "blue"]
for color in colors:
    print(color)
    for x in color:
        print(x)

for k in range(0,100,10):
    print(k)

i = 0
while i < 10:
    print(i)
    i += 1

for i in range(15):
    if (i == 10):
        break
    print("5 X", i+1, "=", 5 * (i+1))
