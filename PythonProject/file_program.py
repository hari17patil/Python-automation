#read the file and print below o/p
#1.1.1.1
file = open("ip.txt",'r')
total ={}

with open("ip.txt",'r') as file:
    #print(file.readlines())//error this line is after reading the file cursor will on end so not able read the again.
    for line in file:
        line = line.strip()
        ip, value =line.split(":")
        #print("IP Address:", ip)
        #print("Value:", value)
        
        total[ip] = total.get(ip,0) + int(value)
        #print("Total per IP Address:", ip, value)
        #print(file.readline())

for ip, total in total.items():
    print(ip, "=", total)

"""for line in file.readlines():
    print(line)"""
       
file.close()