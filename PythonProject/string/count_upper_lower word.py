str = "PyThoN"

upper = 0
lower = 0

for ch in str:
    if 'A' <= ch <='Z':
        upper +=1
    elif 'a'<= ch <='z':
        lower +=1

print(f"Upper words: {upper} and lower words: {lower}")
