class Parent:
    def greet(self):
        print("Hello from Parent")
    
class child(Parent):
    def greet(self):
        super().greet()
        print("Hello from Child")
    

class Grandchild(child, Parent):
    def greet(self):
        super().greet()
        print("Hello from Grandchild")
    
c1 = child()
c1.greet()
#Hello from Parent
#Hello from Child

g1 = Grandchild()
g1.greet()
#Hello from Parent
#Hello from Child
#Hello from Grandchild

print(Grandchild.mro())
#[<class '__main__.Grandchild'>, <class '__main__.child'>, <class '__main__.Parent'>, <class 'object'>]