from collections import Counter 

str = "Hello programming"

vowels =['a', 'A', 'e', 'E', 'i', 'I', 'o', 'O', 'u', 'U']

count = 0
for char in str:
    if char not in vowels:
        count +=1
        print(char)
print(f"toptal consonant in string:{count}")

