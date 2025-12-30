#walrnus opearator (:=) is used to assign values to variables as part of a larger expression.
#it is added 3.8 version of python onwards
#avoid repeating the variable
a = False
print(a)#False
print(a:= True)#True

if (value := int(input("enter number:")) >5):
    print("value is greater than 5")
else:
    print("value is less than or eqauls to 5")

data= [1,2,3,4]
if(n := len(data))>3:
    print(f"list is too long {n} elements")
 
while(line := input("enter frruits name:")) != "quit":
    print(f"you entered {line}")

list1 = [1,2,3,4,9]

result = [Y for x in list1 if(Y:= x*2)>5]
print(result)#[6, 8, 18]