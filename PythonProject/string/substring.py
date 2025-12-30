s = "abababab"

print("ab" in s)
print(s.count("ab"))

word = "ab"

while word in s:
    print("ab is index :", s.index(word))
    print("total count of ab in  string is: ",s.count(word))
    break
