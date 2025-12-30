# time module in python which 
import time
current_time = time.time()
print(current_time)#this return time in seconds from 1 jan 1970

local_time = time.ctime()
print(local_time)#return cureent timme in human redable format string.

t = time.localtime()
print(t)#retrun the struct object with the year-month-day hr:mm:ss yearday...etc

format = time.strftime("%Y-%m-%d %H:%M:%S",t)
print(format)#this will return the formated time as per the given format

print("start") 
time.sleep(3)#this will delay the execution of next line by 3 seconds

print("End")

timestamp = time.mktime(t)
print(timestamp)#this will convert struct time to seconds since epoch
local_time =time.localtime(timestamp)
print(local_time)#this will convert seconds since epoch to struct time


#this code time taken by code to run for for loop 
start = time.time()

# Code block
for i in range(1000000):
    pass

end = time.time()
print("Execution Time:", end - start, "seconds")
