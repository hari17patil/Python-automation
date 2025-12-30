#without built in
txt1 = "listen"
txt2 = "silent"

if sorted(txt1)== sorted(txt2):
    print("Anagram")
else:
    print("Not Anagram")

#with built in
a = "race"
b = "care"

if len(a) != len(b):
    print("not anagram")
else:
    countA= {}
    countB= {}

    for ch in a:
        if ch in countA:
            countA[ch] += 1
        else:
            countA[ch]=1

    for ch in b:
        if ch in countB:
            countB[ch]+=1
        else:
            countB[ch]=1

    if countA == countB:
        print("Anagram")
    else:
        print("Not anagram")

