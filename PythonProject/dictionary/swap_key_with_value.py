d={
    'a':1,
    'b':2,
    'c':3
}
new_d={}
for k,v in d.items():
    new_d[v]=k
print(new_d)#{1: 'a', 2: 'b', 3: 'c'}