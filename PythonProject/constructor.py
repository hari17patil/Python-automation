
print("default constructor")
class Stud:

    def __init__(self):
        print("I am default constructor automatically called")

obj = Stud()


print()
print("****Parameterized constructor****")
class Student:
    def __init__(self, name, age):   # parameters
        self.name = name
        self.age = age

s1 = Student("Alice", 20)
s2 = Student("Bob", 22)

print(s1.name, s1.age)   # Alice 20
print(s2.name, s2.age)

print()
print("****constructor with default arguments****")
class Car:
    def __init__(self, brand="Unknown", year=0):
        self.brand = brand
        self.year = year

c1 = Car("Toyota", 2022)   # with arguments
c2 = Car()                 # without arguments

print(c1.brand, c1.year)   # Toyota 2022
print(c2.brand, c2.year)
