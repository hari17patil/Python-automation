#Hirarchical inheritance is one parent have multiple child 
class Person:
    def __init__(self, name):
        self.name = name
    def showDetails(self):
        print(f"Name is : {self.name}")
    
class Teacher(Person):#child1
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject
    def showDetails(self):
        super().showDetails()
        print(f"Teacher subject is {self.subject}")

class student(Person):#child2
    def __init__(self,name, roll_no):
        super().__init__(name)
        self.roll_no = roll_no
    def showDetails(self):
        super().showDetails()
        print(f"student Roll no is {self.roll_no}")

t1 = Teacher("Harry", "Math")
s1 = student("Rohan", 20)
t1.showDetails()
s1.showDetails()