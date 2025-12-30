ls=[[1,2,3,4],[5,6,7,8]]
flat=[]
for sub in ls:
    for item in sub:
        flat.append(item)
print("Flattened list is :",flat)
