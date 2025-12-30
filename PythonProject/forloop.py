obj = [2,3,4,5,6]

for i in obj:
    print(i*2) # 4,6,8,10,12
    #print(i) # 2,3,4,5,6
print("for loop is executed successfully")
print("****************")

#sum of natural number is 1+2+3+4+5=15
add = 0
for j in range(1,6): #nothing but range(i,j) start i and ends with j-1
    print(j)# 1,2,3,4,5
    add= add+j
print("addition of natural is", add)# 15
print("****************")

# if we want i+2 in (i++) then range(i,j-1,2)
for k in range(1,12,2): #nothing but (i,j-1,i+2)
    print(k)# 1,3,5,7,9,11
print("****************")

# if we want start from 0 to 10
for i in range(11):#range(i) i=0 --> i-1
    print(i)#0 to 10
print("****************")

for i in range(11):#range(i) i=0 --> i-1
    print(i)#0
    break# it will all loop