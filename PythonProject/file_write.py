#file.open("text.txt")# here we are opening the file so it collected in one object
#file.close()#once file is open so we need to close which file we have opened.
#another way is "with" keyword which give solution not to close() file
# in open('file_name.txt', r/w) r=read and w = write this are 2 mode
# which we use the tell which operation we are performing

#program- read file and write in reverse file
with open('text.txt', 'r') as reader:#here write operation we are performing by w as mode
    content = reader.readlines()#readline give ouput in list format [hello, harish patil, how are you....]
    print(content)#[hello, harish patil, how are you....]
    reversed(content)#reverse is function which reverse the list
    with open('text.txt', 'w') as writer:
        for line in reversed(content):#here we iterate till last reveresd(content)
            writer.write(line)#write is which write the inside the file['hey shivaji\n', 'What is going on?\n', 'how are you?\n', 'Harish Patil\n', 'Hello\n']


