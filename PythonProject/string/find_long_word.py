str = "Hello world welcome to Python language"
word = str.split()
long = ""
for i in word:
    if len(i) > len(long):
        long = i
print(f"longest word is:{long} length is:{len(long)}")