d1 ={"a": 1, "b": 2, "c" : 3}
d2 = {"d": 4, "e" : 5, "f" : 6}
#d1.update(d2)
#print("Merged dictionary is :",d1)
for k in d2:
    d1[k]=d2[k]

print(d1)#{'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5, 'f': 6}