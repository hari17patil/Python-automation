ls=["Hello", "hello", "Hello", "Python","Hello",["hello"]]
unique=[]
for i in ls:
    if i not in unique:
        unique.append(i)

print(f"unique elements are :{unique}")