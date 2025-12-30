import re
str = "Harish@17*j"

print(re.sub(r'[^A-z, a-z, 0-9]','',str))

s = "Python@1345%"
result =""
for ch in s:
    if("A"<=ch<="z") or ("a"<=ch<="z") or ("0"<=ch<="9"):
        result+=ch
print(result)

