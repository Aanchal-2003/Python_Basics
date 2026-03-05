                    # ENCAPSULATION
class BankAccount:
    def __init__(self):
        self.__balance = 0
    def deposit(self, amt):
        self.__balance += amt
    def get_balance(self):
        return self.__balance
    
acc = BankAccount()
acc.deposit(1000)
print(acc.get_balance())
# print(acc.__balance)      # Error

# Use 'getter' and 'setter' to access the private data safely
class Student:
    def __init__(self):
        self.__name = ""
    def get_name(self):
        print(self.__name)
    def set_name(self, name):
        self.__name = name

student1 = Student()
student1.set_name("Main admin")
student1.get_name()


                         # PYTHON LAMBDA FUNCTION
add = lambda a, b : a+b
print(add(1,2))

# map() function
numbers = [1, 2, 3,4]
result = list(map(lambda x: x*x, numbers))
print(result)

# filter() function
result1 = list(filter(lambda x: x % 2 == 0,numbers))
print(result1)

                       # PYTHON MODULES
# Built-in modules
import math
print(math.sqrt(16))

# User defined modules

