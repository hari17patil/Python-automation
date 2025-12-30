days =["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

for  i in days:
    if days.index(i)%2 == 0:
        print(i)
    else:
        print(i[::-1])