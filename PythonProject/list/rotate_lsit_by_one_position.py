ls=[1,2,3,4,5]
lst= ls[-1]
for i in range(len(ls)-1,0,-1):
    ls[i] = ls[i-1]
ls[0]=lst
print(ls)

