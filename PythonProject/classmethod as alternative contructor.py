# it used when we want to intialize object with different format of data
#__init__method initialize data in specific format but when data is stored in diff format like string, dictionary, json..
#then we create alternative constructor as class method
#declaration is same as class method

class Emp:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    #Alternative constructor
    @classmethod
    def Diff_data(cls, data):#cls is class
         return cls(data.split("-")[0], int(data.split("-")[1]))#string format data int for type cast salary string to int


e1 = Emp("Harry", 100000)
print(e1.name)#harry
print(e1.salary)#100000

data = "John-120000"#string format
e2 = Emp.Diff_data(data)#using class name we call the class method and assigned to e2 object
print(e2.name)#John
print(e2.salary)#120000
