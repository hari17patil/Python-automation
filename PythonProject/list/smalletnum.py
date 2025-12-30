ls=[1,4,6,7,90,0]
smallest =ls[0]

for i in ls:
    if i<smallest:
        smallest=i
print("Smallest number in the list is :",smallest)

print("Using min function :",min(ls))