class Animal:
    def make_sound(self):
        print("Aninal sould are making sound are")

class Dog(Animal):
    def make_sound(self):
        print("Dog's Bark")
    
class Cat(Animal):
    def make_sound(self):
        print("Cat's Meow")

A1 = Animal()
A1.make_sound()
d1 =  Dog()
d1.make_sound()
c1 = Cat()
c1.make_sound()

"""Output"""
# Aninal sould are making sound are
# Dog's Bark
# Cat's Meow