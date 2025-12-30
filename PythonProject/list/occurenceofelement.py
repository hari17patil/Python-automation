ls=[1,2,3,4,4,1,2,3,4,5,5,4,6,7,8]
occur = {}
for i in ls:
    if i in occur:
        occur[i] += 1
    else:
        occur[i] = 1 
print("Occurrence of each element in the list is :",occur)

count={}
for i in ls:
    count[i]= count.get(i,0)+1
print("Occurrence of each element in the list using get method is :",count)