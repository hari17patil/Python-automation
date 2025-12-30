class Vector:
    def __init__(self,x,y,z):
        self.x = x
        self.y = y
        self.z = z
    def __str__(self):#this  dunder method is used for printhing the object attribute withut Calling method.
        return f"{self.x}x + {self.y}y + {self.z}z"
    
    def __add__(self, obj):# this dunder method is used for operator overloading add takes 2 argument obj1 and obj2
        return f"{self.x + obj.x}x + {self.y + obj.y}y + {self.z + obj.z}z"

    
v1 = Vector(10,20,30)
print(v1)

v2 = Vector(5, 5, 5)
print(v2)

print(v1 + v2)# 15x + 25y + 35z this method will give the output for add operator using __add__ method
