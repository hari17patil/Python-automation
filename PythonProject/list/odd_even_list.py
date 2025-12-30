ls= [1,2,3,4,56,78,9,0]
odd = even = 0

for i in ls:
    if i%2 == 0:
        even +=i
    else:
        odd +=i
print("Sum of even numbers :",even)
print("Sum of odd numbers  :",odd)

ls=[10,21,32,43,54,65,76,87,98,109]
odd=[]
even =[]
for i in ls:
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
print("Even numbers in the list are :",even) 
print("Odd numbers in the list are  :",odd)