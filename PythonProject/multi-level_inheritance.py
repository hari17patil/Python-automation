#multilevel inheritance nothing but grand parent-> parent -> child. 
class Man:
    def __init__(self,name, age):
        self.name = name
        self.age = age
    def showDetails(self):
        print(f"Man name {self.name} and age is {self.age}")


class Emp(Man):
    def __init__(self,name, age , city):
        super().__init__(name, age)
        self.city = city

    def showDetails(self):
        super().showDetails()
        print(f"city is {self.city}")


class Cricter(Emp):
    def __init__(self, name, age, city, lang):
        super().__init__(name, age, city)
        self.lang = lang

    def showDetails(self):
        super().showDetails()
        print("lang is", self.lang)

c1 = Cricter("Harry",  29, "Dhule", "MARATHI")
c1.showDetails()

"""Output"""
# Man name Harry and age is 29
# city is Dhule
# lang is MARATHI