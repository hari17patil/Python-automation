ls=[1,2,3]
lst=[4,5,6]
merge=ls+lst
print("Merged list is :",merge)

ls.extend(lst)
print("Merged list using extend method is :",ls)

for i in lst:
    ls.append(i)
print("Merged list using append in loop is :",ls)