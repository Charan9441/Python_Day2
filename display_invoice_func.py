# def display_invoice(username,amount,due_date):
#     print(f"Hello {username}")
#     print(f"Your bill of ${amount:.2f} is due:{due_date}")
# display_invoice("JoeSchmo",100.01,"01/02") 
"""
# Basic calculator functions 

import re


def add(x, y):
    z = x + y
    return z 
def sub(x, y):
    z = x - y
    return z 
def multi(x, y):
    z = x * y
    return z 
def divide(x, y):
    try:
        z = x / y
        return z
    except ZeroDivisionError:
        print("Division by zero.")
        return None

x = int(input("Enter a number:"))
y = int(input("Enter a number:"))


print(add(x,y))
print(sub(x,y))
print(multi(x,y))
print(divide(x,y)) """

 

# Full name.py
def create_name(name, middle,last):
    first = name.capitalize()
    middle = middle.capitalize()
    last = last.capitalize()
    full_name = first + " " + middle + " " + last
    return full_name

name = input("Enter your first name: ")
middle = input("Enter your middle name: ")
last = input("Enter your last name: ")

print(create_name(name, middle, last))