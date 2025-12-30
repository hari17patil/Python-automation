ls = [1,3,4,6,7,8,9,3,4,1,6]
ls.remove(3)#remove first occurence only not second or more
print(ls)

#remove all occurence of element 3
x=3
for i in ls:
    if i==x:
        ls.remove(i)
        print(ls)   