from collections import Counter
str = "aaaadhaha"
char = 'a'
count = 0
for i in str:
    if i == char:
        count+=1
print(count)
print(Counter(str))#Counter({'a': 6, 'h': 2, 'd': 1})

