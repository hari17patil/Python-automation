d={
    "a":10,
    "b":20,
    "c":50
    }
print("Maximum value in the dictionary is :",max(d.values()))#Maximum value in the dictionary is : 50

max_key=""
max_val =0

for k in d:
    if d[k] > max_val:
        max_val = d[k]
        max_key = k
print("Maximum value in the dictionary is :",max_val,"for key :",max_key)#Maximum value in the dictionary is : 50 for key : c