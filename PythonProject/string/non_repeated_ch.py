s =  "automation"

for ch in s:
    if s.count(ch)==1:
        print(ch)
        

str = "hello"
char = {}

for  ch in str:
    if ch in char:
        char[ch]+=1
    else:
        char[ch]=1
for i in char:
    if char[i]==1:
        print(i)
