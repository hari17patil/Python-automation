value =[1,2,"Rahul", 3,4]
# list is datatype which hold multiple values and multiple data type values
# list is unlock[mutable data type]
print(value[0]) # 1
print(value[2]) # Rhaul
print(value[-1]) # -1 print the last value which inside the list output= 4

print(value[-2]) #3

print(value[1:3]) #here the starts from 1 index to 3-1=2 output= [2, 'Rahul']
value.insert(3, "Patil")# inserted new value at 3 index

print(value)

value.append("Sanjay")# which add value at last in list
print(value)

value[2]= "Harry"# updating 2 index op [1, 2, 'Harry', 'Patil', 3, 4, 'Sanjay']
print(value)
del value[1]# deletig the value of index 1 op [1, 'Harry', 'Patil', 3, 4, 'Sanjay']
print(value)