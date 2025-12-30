ls = [3,4,5,3,5,3]
dup=[]
for i in ls:
    if ls.count(i)>1 and i not in dup:
        dup.append(i)
print("Duplicate elements in the list are :",dup)

