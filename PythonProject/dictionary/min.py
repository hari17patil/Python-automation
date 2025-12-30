d={
    "a":10,
    "b":20,
    "c":50
    }
min_val = float('inf')   # initialize to a very large value #float('inf') represents positive infinity
min_key = "" 

for k in d:
    if d[k] < min_val:
        min_val = d[k]
        min_key = k

print("Min key:", min_key)
print("Min value:", min_val)
