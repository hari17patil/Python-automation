d = {
    'a': 10,
    'b':20,
    'c':5,
    'd':10,
    'e':30
}

for k, v in sorted(d.items(), key=lambda x:x[1]):
    print(k,v)

"""
c 5
a 10
d 10
b 20
e 30

"""