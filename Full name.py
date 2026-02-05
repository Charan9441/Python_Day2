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