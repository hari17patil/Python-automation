from collections import Counter
str = "Hello programming hello"
dup = set()
count  = 0
for char in str:
    if str.count(char)>1:
        dup.add(char)
        count +=1
print(Counter(str))#Counter({'l': 4, 'o': 3, 'e': 2, ' ': 2, 'r': 2, 'g': 2, 'm': 2, 'H': 1, 'p': 1, 'a': 1, 'i': 1, 'n': 1, 'h': 1})
print(f"duplicate words are : {dup} and count is :{count}")#duplicate words are : {'r', 'm', 'e', 'o', 'l', ' ', 'g'} and count is :17

s = "Automation automation"
cnt = {}
for char in s:
    if char in cnt:
        cnt[char]  = cnt[char] + 1
    else:
        cnt[char] = 1

print(cnt)#{'A': 1, 'u': 2, 't': 4, 'o': 4, 'm': 2, 'a': 3, 'i': 2, 'n': 2, ' ': 1}

#print removed duplicate
t = "Hello World"
result = ""
for char in t:
    if char not in result:
        result += char
print(result)#Helo Wrd