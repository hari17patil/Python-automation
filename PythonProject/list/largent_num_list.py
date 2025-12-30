ls = [12,23,45,67,89,90,34,22,11,10]
largest = ls[0]
for i in ls:
    if i> largest:
        largest =i
print("Largest number in the list is :",largest)


print("Using max function :",max(ls))