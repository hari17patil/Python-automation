#access specifier are the limit access of class variable and class methods
# outside the class in case of inheritance

print("*****Public specifier****")
class Student:
    def __init__(self):
        self.name = "Harry"
        self.age = 23

s1 = Student()
print(f"student name is:{s1.name}\nage is:{s1.age}")#student name is:Harry and age is:23\\\

print("****Private specifier****")
class Emp:
    def __init__(self):
        self.__name = "Rahul"
        self.__age = 25

e1 = Emp()
#print(e1.__name, e1.__age)# here we can access private directly
"""to see private variable and method we need use name mangling concept 
we which change private variable name and method name indirectly for access """
print(e1._Emp__name)#name manling output is rahul
print(e1._Emp__age)#name manling output is 25
print(e1.__dir__())# this method show which varible and method are call name in console

print("*****Protected specifier****")

class Programmer:
    def __init__(self):
        self._lang= "Python"#protected variable of parent class
    def _show(self):#protected method of parent class
        print("Hello, It is python programming")

class Project(Programmer):
    def __init__(self):
        #super().__init__()
        self._name = "AI"#protected variable of child class
    def _dislplay(self):#protected methed of child class
        print("Hello, It is AI project")
P1= Programmer()#parent class object
P2 = Project()#child class oject
P1._show()
P2._show()
print(P2._name)
P2._dislplay()
print(dir(P2))# it is a method which print the method and variable call by object 








