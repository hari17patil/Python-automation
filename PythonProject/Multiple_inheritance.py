#multiple inheritance is nothing but multiple parent and single child

class Emp:
    def __init__(self, name):
        self.name = name
    def show(self):
        print(f"Employee name is: {self.name}")
        
class Dancer:
    def __init__(self, dance):
        self.dance = dance
    def show(self):
        print(f"Dance perform is: {self.dance}")

class Skill(Dancer, Emp):#MRO method resolution order left to right
    def __init__(self,name,dance):
        self.name = name
        self.dance = dance

s1 = Skill("Harry","Break dance")
print(s1.name)
print(s1.dance)
s1.show()