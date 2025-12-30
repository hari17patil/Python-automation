#static method is utility method that belong to the class[for better organization purpose we use static method]
#static method is normal function with self and cls as argument
#starts with @staticmethod
#we can call using class name or object name

class mathop:
    def __init__(self, a, b):#constuctor
        self.a= 10
        self.b = 20

    def add(self,n):#class method with self
        print(self.a + self.b +n )

    @staticmethod
    def sum(c,d):
        print(c+d)

m = mathop(10,20)
m.add(10)#call class method with self arg
mathop.sum(20,30)#static method call with class name
m.sum(30,40)#staticmethod call with object name

