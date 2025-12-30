ls = [ 1,3,6,9,10,12,1,2,34,57]

ls[0]=12
print(ls[0])#12

ls[1:3]=[20,31]
print(ls[1:3])#[20, 31]

ls[1:3]= [12] #Change the second and third value by replacing it with one value:
print(ls[1])#12, 9 here 9 is next value after 12
print(ls)#[12, 12, 9, 10, 12, 1, 2, 34, 57]

ls.append(10000)#Adding an element at the end of the list
print(ls)#[12, 12, 9, 10, 12, 1, 2, 34, 57, 10000]


ls.insert(2,5000)#Adding an element at specific index
print(ls)#[12, 12, 5000, 9, 10, 12, 1, 2, 34, 57, 10000]

ls1 = [111,222,333]
ls.extend(ls1)#To append elements from another list to the current list, use the extend() method.
print(ls)#[12, 12, 5000, 9, 10, 12, 1, 2, 34, 57, 10000, 111, 222, 333]

tuple= (123,456)
ls.extend(tuple)
print(ls)#[12, 12, 5000, 9, 10, 12, 1, 2, 34, 57, 10000, 111, 222, 333, 123, 456]
dictionary = {'a':1,'b':2}
ls.extend(dictionary)
print(ls)#[12, 12, 5000, 9, 10, 12, 1, 2, 34, 57, 10000, 111, 222, 333, 123, 456, 'a', 'b']
str = "hello"
ls.extend(str)
print(ls)#[12, 12, 5000, 9, 10, 12, 1, 2, 34, 57, 10000, 111, 222, 333, 123, 456, 'a', 'b', 'h', 'e', 'l', 'l', 'o']

ls.remove(12)#Removes the first occurrence of a value

ls.pop(1)#Removes the element at the specified position index
ls.pop()#Removes the last element if index is not specified
print(ls)#[12, 9, 10, 12, 1, 2, 34, 57, 10000, 111, 222, 333, 123, 456, 'a', 'b', 'h', 'e', 'l', 'l']

del ls[2]#Deletes the element at the specified index
print(ls)#[12, 9, 12, 1, 2, 34, 57, 10000, 111, 222, 333, 123, 456, 'a', 'b', 'h', 'e', 'l', 'l']
#del ls      #Deletes the entire list

#ls.clear()#Clears the list but list still exists without elements
#print(ls)#[]

#ls.sort()
#Sorts the list in ascending order with  alpha numerical order her with get TypeError: '<' not supported between instances of 'str' and 'int'

print(ls)#[1, 2, 9, 12, 12, 34, 57, 111, 123, 222, 333, 456, 10000, 'a', 'b', 'e', 'h', 'l', 'l']

ls.reverse()#Reverses the list
print(ls)#[ 'l', 'l', 'h', 'e', 'b', 'a', 10000, 456, 333, 222, 123, 111, 57, 34, 12, 12, 9, 2, 1]

def myfunc(n):
  return abs(n - 50)

thislist = [100, 50, 65, 82, 23]
thislist.sort(key = myfunc)
print(thislist)

"""
Method	Description
append()	Adds an element at the end of the list
clear()	Removes all the elements from the list
copy()	Returns a copy of the list
count()	Returns the number of elements with the specified value
extend()	Add the elements of a list (or any iterable), to the end of the current list
index()	Returns the index of the first element with the specified value
insert()	Adds an element at the specified position
pop()	Removes the element at the specified position
remove()	Removes the item with the specified value
reverse()	Reverses the order of the list
sort()	Sorts the list
"""