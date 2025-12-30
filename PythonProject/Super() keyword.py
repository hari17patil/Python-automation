#super() keyword is used for calling methods of parent class into child class

class  Emp:
    def __init__(self,name , id):
        self.name = name
        self.id  =  id

class Programmer(Emp):
    def __init__(self, name, id, lang):
        super().__init__(name, id)#here child name  and id is initialize in parent using super keyword
        self.lang = lang#child class attribute

e1 = Emp("Harry", 240)
p1 = Programmer("Rohan",420, "Python")
print(p1.name)#Rohan
print(p1.id)#420
print(p1.lang)#Python