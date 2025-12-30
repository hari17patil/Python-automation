str ="Hello programming"
vowels =['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O',  'U']
count = 0
for char in str:
    if char in vowels:
        count += 1
        print(char) 
print("Total Vowels in string:", count)