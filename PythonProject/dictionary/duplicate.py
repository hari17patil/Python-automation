d = {
    "a" : 10,
    "b" : 20,
    "c" : 20,
    "d" : 10,
    "e" : 30
}
seen = []
dup = []
for i in d.values():
    if i in seen and i  not in dup:
        dup.append(i)
    else:
        seen.append(i)
print(dup)
print(seen)
     