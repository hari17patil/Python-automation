# class:-its user defined blueprint or prototype.
#object instance of class.
class Calulator:
    num = 100

    def getData(self):
        print("inside the class calculator")

obj1 = Calulator()#creation of object in python
obj1.getData()
print(obj1.num)