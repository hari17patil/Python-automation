ls=[1,2,3,4,6,6,7,3,4,4,3,9,1]

for i in range(len(ls)):
    for j in range(i+1,len(ls)):
        if ls[i]>ls[j]:
            ls[i],ls[j]=ls[j],ls[i]
print("Sorted list is :",ls)           

#Using sort function
print("Using sort function :",sorted(ls))