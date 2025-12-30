ls1=[1,2,3,4,4,5,6]
ls2=[4,5,6,2,1]

common=[]
for i in ls1:
    if i in ls2:
        common.append(i)
print("Common elements in both lists are :",common)
#Using set intersection
print("Using set intersection :",set(ls1).intersection(set(ls2)))


