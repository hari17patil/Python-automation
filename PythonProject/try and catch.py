#try- try is which tell that block code which might fail
#catch- for catch in python we use 'except' keyword which handle failure error msg as user want

try:
    with open('xyz.txt', 'r') as reader:# here xyz is not present
        reader.read()

except:#user error msg
    print("file is not present")

try:
    with open('xyz.txt', 'r') as reader:
        reader.read()
except Exception as e:
    print(e)#[Errno 2] No such file or directory: 'xyz.txt' here we are actual printing the python error msg

#try and catch will be useful when pop handling then click or throw exception

finally:
    print("cleaning the resources")#cleaning the resources
# finally is always associated with try and except block which always execute after try or except is fail
#finally useful in teardown which set up for cookies or environment
