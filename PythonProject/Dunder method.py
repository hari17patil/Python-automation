#Dunder method are magic method or special method
#define with starts and end with __init__ underscore
#this method customize the classes let object behave like a built-in type
#it supports encapsulation

class  Emp:
    def __init__(self, name):#dunder method
        self.name = name

    def __len__(self):
         i = 0
         for c in self.name:
             i += 1
         return i
    def __str__(self):
        return f"Employee name is :{self.name}"

    def __repr__(self):
         return f"Employee is '{self.name}'"
    def __call__(self):#call method is call with directly using obj_name()
        print("This is call method")


e1 = Emp("Harry")
print(len(e1))# output is 5 len() method was define like__len__() but when we called this method we call like len()
# len() take obj as argument which return len of object
# its work basically on string or list
# len() we need to call
print(e1)#op-Employee name is :Harry [here no need to call str() and repr() fun separately if we want we can call
print(str(e1))#Employee name is :Harry [we are calling str() manually
print(repr(e1))#Employee is 'Harry'
# the repr() recreate the object when str() is prent and we call object and repr() separately that time str() is execute and repr() will skip
e1()#op-This is call method [this object funtion calls call() method directly


