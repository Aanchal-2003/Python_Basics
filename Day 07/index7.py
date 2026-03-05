                       # OOPs (Object Orientiated Programming)
class greet:
    def addData(self):
        print("Heelo")
    def main(self):
        print("Heelo 2...")

a = greet()
a.addData()
a.main()


# Calculator
class calc:
    def addData(self, num1, num2):
        print(num1 + num2)
    def subData(self, num1, num2):
        print(num1 - num2)
    def multiData(self, num1, num2):
        print(num1 * num2)
    def divideData(self, num1, num2):
        print(num1 / num2)

obj = calc()
obj.addData(20, 10)
obj.subData(20, 10)
obj.multiData(20, 10)
obj.divideData(20, 10)
        

                  # CONSTRUCTOR

# Default constructor
class MobilePhone:
    def __init__(self, phonename, phoneprice):
        print(phonename, phoneprice)

c = MobilePhone('vivo', 2000)


class car:
    def __init__(self, carname, carprice):
        print(f'Car name is {carname} and car price is {carprice}')

a = car('Audi', 2000000)


# Create methods using 'self' keyword
class Car:
    def __init__(self):
        self.name = 'Audi'
        self.price = 200000
        self.model = 2002
    
car = Car()
print(car.name)
print(car.price)
print(car.model)


# Parameterized constructor
class Car:
    def __init__(self, name, model, price):
        self.carname = name
        self.model = model
        self.price = price
    
car = Car('Honda', 2002, 20000000)
print(car.carname)
print(car.model)
print(car.price)


class MobilePhone:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def showData(self):
        print(f'Mobile name is {self.name} and its price is {self.price}')

x = MobilePhone('redmi', 3000)
y = MobilePhone('mi', 5000)
x.showData()
y.showData()


# Attribute - Data (Variables)
class Mobile:
    discount = 0.1    # class attribute

    def __init__(self, brand, price):
        self.brand = brand   # instance attribute
        self.price = price

print(Mobile.discount)
print(Object.brand)
print(Object.price)
 