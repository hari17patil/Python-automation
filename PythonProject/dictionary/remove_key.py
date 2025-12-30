d={
    "a" : 1,
    "b" : 2,
    "c" : 3 
}

if "b" in d:
    d.pop("b")
print(d)

key = "a"
if  key in d:
    del d[key]

print(d)
