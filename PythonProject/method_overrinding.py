#method overriding is concept always with inheritance
#it is overriding parent class method in child class
#when we override the method in child signature should match with parent class method.arg can be changed
#if we callmethod using the child class object first child method with execute then parent method
#to avoid above condition we need to used super() keyword inside child method super().parent_method(_)
#"overriding" is decided in python at runtime which method to call as child declaration
class Parent:
    def show(self,x):
        print("parent method ",x)

class Child(Parent):
    def show(self, x, y):
        super().show(x)#calling parent class method using super keyword
        print("child method ",x ,y)

c = Child()
c.show(5,10)
#output-
#parent method  5
#child method  5 10