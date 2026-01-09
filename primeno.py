al = [-10, 2, -3, 1, 0] 
bl = ['a', 'y', 'c']
al. sort(key=lambda n: abs(n) + 1) 
bl.sort() 
print (al, bl)

def fna(n) : 
    return abs (n) + 1 
print(fna(-10)) 
print ((lambda n: abs(n) + 1+ n) (-10))


s= "Python" 
s+= "3" 
s+= "2" + "2"
print(s)

lin = ["a", "b", 1, [2,4], {'a':6, 'b':['abc', 'def']}]
print(lin[4]['b'][1][1])
res = lin[4]['b'][1][1]

data = {'name': 'Alice', 'age': 30, 'city': 'New York'}
print(data['name'])



a= float(input("Enter First Number: "))
b= float(input("Enter Second Number: "))
print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")  
print(f"{a} / {b} = {a / b}")
print(f"{a} // {b} = {a // b}")

import datetime

current_year = datetime.datetime.now().year

name = input("Enter Name: ")
age = int(input("Enter Age: "))
city = input("Enter City: ")
hobby = input("Enter Hobby: ")

birth_year = current_year - age
print("Your profile")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Birth Year: {birth_year}")
print(f"City: {city}")
print(f"Hobby: {hobby}")


def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

temp = float(input("Enter temperature: "))
unit = input("Enter unit (C/F): ").upper()

if unit == 'C':
    f = celsius_to_fahrenheit(temp)
    print(f"{temp} C is {f:.2f} F")
elif unit == 'F':
    c = fahrenheit_to_celsius(temp)
    print(f"{temp} F is {c:.2f} C")
else:
    print("Invalid unit. Please enter C or F.")