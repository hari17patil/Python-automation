"""instance variable are object variable which  have their own copy
defined using self inside constructor __init__
 changing one object does not affect to another object"""

'''
Class variable is belong to class itself which shared by all object
class variable is defined inside the class and outside of method
All object share same value
if we change using class name class variable it will affect to all object
'''
class Emp:
    company_name="Apexon"#class variable
    no_of_emp= 0#class variable
    def __init__(self, name):
        self.name = name#instance variable
        self.hike = 0.5#instace variable
        Emp.no_of_emp +=1#class variable but when emp object is created that time no of emp is getting + 1

    def showdetails(self):
        print(f"company name is{self.company_name} EMP name is {self.name} and hike is {self.hike} no of number is{Emp.no_of_emp}")


e1 = Emp("Harish")
e1.hike = 0.8#here i am changing hike for e1 object
e1.showdetails()#company name isApexonEMP name is Harish and hike is 0.5 no of number is 1

e2 = Emp("Shivaji")
e2.company_name="Apexon india"#company name isApexon india EMP name is Shivaji and hike is 0.5 no of number is2
e2.showdetails()#company name isApexon india EMP name is Shivaji and hike is 0.5 no of number is2

