                  # PYTHON INHERITANCE
class Vehicle:
    def start(self):
        print("Engine started")

class Car(Vehicle):
    def music(self):
        print("Playing music")

c = Car()
c.start()    # from parent class
c.music()    # from child class


# Single Inheritance
class Person:
    def info(self):
            print("Amit", 23)

class Student(Person):
    def info2(self):
        print(102)

c = Student()
c.info()
c.info2()

# Multiple Inheritance
class Father:
     def father_name(self):
          print("Father name is Mahesh")

class Mother:
     def mother_name(self):
          print("Mother name is Ridhi")

class Child(Father, Mother):
     pass

c = Child()
c.father_name()
c.mother_name()

# Multilevel Inheritance
class Company:
     def company_name(self):
          print("Mahendra")

class Employee(Company):
     def employee_name(self):
          print("Emp. name is Ram")
     def employee_id(self):
          print("Emp. ID is ES121")

class Manager(Employee):
     def depart(self):
          print("Sales")

a = Manager()
a.company_name()
a.employee_id()
a.employee_name()
a.depart()

# Hierarchical Inheritance
class Parent:
     def e_name(self):
          print("Shyam")
     def e_salary(self):
          print(30000)

class Developer(Parent):
     def programming_language(self):
          print("Pyhton")

class Designer(Parent):
     def design_tool(self):
          print("GUI")

d = Developer()
d.e_name()
d.e_salary()
d.programming_language()

x = Designer()
x.e_name()
x.e_salary()
x.design_tool()

# Hybrid Inheritance
class Company:
     def company_name(self):
          print("Bullet")

class Employee(Company):
     def employee_name(self):
          print("Rahul")

class Manager:
     def depart(self):
          print("Sales")

class Intern(Employee, Manager):
     def internship_duration(self):
          print("6 months")

i = Intern()
i.company_name()
i.employee_name()
i.depart()
i.internship_duration()

# Polymorphism
class Animal:
     def sound(self):
          print("Some sound")
    
class Dog:
     def sound(self):
          print("Bark")

a = Animal()
d = Dog()

a.sound()    # Some sound
d.sound()    # Bark

# Duck Typing (Informal Polymorphism)
class Text:
     def display(self):
          print("Showing Text")

class Image:
     def display(self):
          print("Showing Image")

def render(obj):
     obj.display()

render(Text())
render(Image())