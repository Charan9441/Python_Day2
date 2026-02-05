# Car.py
class Car:
    def display(self):
        print("This is a car.")
Thar = Car()
Thar.display()

class Car_renault:
    def __init__(self,name,color,price,fuel_type):
        self.name = name
        self.color = color
        self.price = price
        self.fuel_type = fuel_type
    def display(self):
        print("Output :")
        print("Car name:", self.name)
        print("Car color:", self.color)
        print("Car price:", self.price)
        print("Car fuel type:", self.fuel_type)

a = Car_renault("Ferrari","Red","5000000","Petrol")
a.display()