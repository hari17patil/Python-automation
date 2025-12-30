ls = [1,2,3,45,56]
total =0
for i in ls:
    total +=i
print(total)
print(sum(ls))    

#print(ls[2:4])#[3, 45]
#print(ls[:4])#[1, 2, 3, 45]
#print(ls[2:])#[3, 45, 56]
#print(ls[-4:-1])#[2, 3, 45]
#print(ls[-3:])#[3, 45, 56]
#print(ls[:-2])#[1, 2, 3]
#print(ls[:])#[1, 2, 3, 45, 56]
#print(ls[-1])#56
#print(ls[-3])#3
#print(ls[0])#1
#print(ls[::-1])#[56, 45, 3, 2, 1]
#print(ls[::-2])#[56, 3, 1]
#print(ls[::2])#[1, 3, 56]
#print(ls[1::2])#[2, 45]
#print(ls[::3])#[1, 45]