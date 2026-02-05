# phone.py
class Phone:
    def __init__(self, name, color, price, feature):
        self.name = name
        self.color = color
        self.price = price
        self.feature = feature

    def display(self):
        print("Output :")
        print("phone name:", self.name)
        print("phone color:", self.color)
        print("phone price:", self.price)
        print("phone feature:", self.feature)


if __name__ == "__main__":
    a = Phone(input("enter phone name: "), input("enter phone color: "), input("enter phone price: "), input("enter phone feature: "))
    a.display()