with open("task.txt",'w') as file:
    file.write("Line 1\n")
    file.write("Line 2\n")
    file.write("Line 3\n")
with open("task.txt",'r') as file:
    print(file.read())

