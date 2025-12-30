#sh-util is short form of shellf util in python
#it module provides a higher level interface for file operations and directories
import shutil
import os
shutil.copy("add.py","addition.py")# this line copies and crate  the content of add.py to addition py file

shutil.copy2("add.py","plus.py")# this method also copies the metadata of the file along with content andtimestamp when created time
#shutil.copytree("file handling","my_tutorial")# this method copies the entire directory and its content to new directory
#comment the code due to its already present so it throw error

shutil.move("file handling/file.txt", "file.txt")

shutil.rmtree("my_tutorial")#this method removes the entire directory along with its content

os.remove("file.txt")#this funtion removes the file from the directory but its present in os library
