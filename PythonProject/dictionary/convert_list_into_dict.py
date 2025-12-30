"""ls1 = ["name", "age", "city"]
ls2 = ["Harish", "24", "pune"]
d={}
for i in range(len(ls1)):
    d[ls1[i]]= ls2[i]
print(d)#{'name': 'Harish', 'age': '24', 'city': 'pune'}"""
l1=[1,2,3,4]
l2=[7,4,5,6,5]
#dic=dict.fromkeys(l1, l2)

dic={}
for i in range(len(l1)):
        dic[l1[i]]=l2[i]

print(dic)