#Class method that belong to class not to object
# it declare with @classmethod decorator
#it can call using class_name
#if we are calling using the object it will treated object
#it take "cls" as argument

class Emp:
    company = "Apple"
    def show_details(self):
        print(f"EMP name is: {self.name} and company is: {self.company}")

    @classmethod#class method
    def change_company(cls, new_company):#cls is class argument
        cls.company = new_company#here we assigned cls.var to class variable

e1 =Emp()
e1.name= "Harry"
e1.show_details()#EMP name is: Harry and company is: Apple
e1.company = "Tesla"#here treated as object so original value did not changed.
e1.show_details()#EMP name is: Harry and company is: Tesla
print("Class variable after  new assignment:",Emp.company)#Class variable after  new assignment: Apple

