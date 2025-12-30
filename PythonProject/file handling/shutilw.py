import shutil
import os

shutil.copy("file1.txt", "Myfolder/file1.txt")
shutil.move("file1.txt", "Myfolder/myfile.txt")
os.remove("this.txt")