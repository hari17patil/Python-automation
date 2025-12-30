
class Calulator:
    num = 100


    def __init__(self, a, b):
        self.firstname = a
        self.lastname = b


    def getData(self):
        print("inside the class calculator")

    def sum(self):
        return self.firstname + self.lastname + Calulator.num

'" here firstname and lastname are object variable and num is class variable'''


obj1 = Calulator(10, 20)#creation of object in python
obj1.getData()
print("sum of number is:",obj1.sum())
print(obj1.firstname)
print(obj1.lastname)

obj2 = Calulator( 20, 30)
obj2.getData()
print("sum of number is:",obj2.sum())
print(obj2.firstname)
print(obj2.lastname)