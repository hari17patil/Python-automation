total={}
with open("ip.txt","r") as file:
    for  line in file:
        line=line.strip()
        k,v=line.split(':')
        total[k]=total.get(k,0)+int(v)
print(total)
for i, v in total.items():
    print(i,":",v)