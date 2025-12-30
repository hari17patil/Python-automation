str = "Hello123"
ch =""

for i in  str:
    if i.isdigit():
        ch =ch + i

print("String contains digit",ch)     

s = "12345"
print(s.isdigit())