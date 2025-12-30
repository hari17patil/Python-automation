a = 4
'''while a < 5: # we 4<5 it while execute infinitely 
    print(a)'''
while a < 10:# here start from a later a+1 till a < 10
    print(a)#4, 5,6,7,8,9
    a= a+1

print("*******")

b=4
while b > 1:# it will form 4-->4-1-->3-1-->2-1-->1>1==false
    if b != 3:
        print(b)# 4,2
    b= b-1
print("*******")

# break statement
m=4
while m > 1:
    if m == 3:
        break# in python if break statement is present inside it stop execution
    print(m)#4
    m= m-1#3
print("*******")

k=10
while k > 1:
    if k == 6:# if k=6 it break if and while loop directly
        break# in python if break statement is present inside loop once condition is true it stop execution
    print(k)#10,9,8,7
    k= k-1#3

print("********")

j = 10
while j > 1:
    if j == 9:
        j = j-1
        continue

    if j == 7:
        break
    print(j)
    j = j - 1

print("*******")
n = 10
while n > 1:
    if n == 9:
        continue
    print(n)# 10
    n = n-1#10-1=9
'''it will print only 10 becoz once the 10-1=9 done
         it continue as 9 only wont next step, it will skip continue as 9,
         9>1 yes 9===9 yes then continue it will as infinite loop '''

