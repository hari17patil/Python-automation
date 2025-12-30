file = open("text.txt")# it open file which present inside same folder or specify proper path and collented in one variable
'''Text file
Hello
Harish Patil
how are you?
What is going on?
'''
#file.read()# it will read the file left to right
#print(file.read())it will read Whole file
#print(file.read(5))#it will the 5 character of file #Hello
print(file.readline())#it readline where cursor will be present #Hello
print(file.readline())#Harish Patil
print(file.readline())#how are you?



#Program- read all file using readline() methon
"""
line = file.readline()# here we required obe var for camparison and collection so
while line != "":#it will compare the file till the blank space
    print(line)
    line=file.readline()
   """

#Alternative for above program using readlines()
# it is funtion which all line which present inside the file
# it gives output in list format  ["line1","line2"....]
# so we need to iterator and print line
for line in file.readlines():
    print(line)#line is nothing but i in list it will iterate all line and print 

file.close()