#dir()print all method and attribute which is available for object
x=[1,2,3]
print(dir(x))# output will below method and attributes
"""
Method	Description
append(x)	Add an item x to the end of the list
extend(iterable)	Add all items from another iterable (like list/tuple)
insert(i, x)	Insert item x at position i
remove(x)	Remove first occurrence of x
pop([i])	Remove and return item at position i (last item if i not given)
clear()	Remove all items from the list
index(x[, start[, end]])	Return index of first occurrence of x (error if not found)
count(x)	Return number of times x appears in list
sort(key=None, reverse=False)	Sort the list in place
reverse()	Reverse the elements of the list in place
copy()  retrun a shallow copy of the list
Special Functions / Operators for Lists
Operator / Function	Description
len(list)	Number of items
max(list)	Largest element
min(list)	Smallest element
sum(list)	Sum of elements (if numeric)
sorted(list)	Returns a new sorted list (doesn’t modify original)
list(iterable)	Create a list from iterable
in / not in	Membership test (x in list)
+	Concatenate lists
*	Repeat list
"""

###__dict__ it is dictionary  attribute which return the dictionary representation of object attribute

class Emp:
    def __init__(self):
        self.name = "Harry"
        self.salary = 10000

e1= Emp()
print(e1.__dict__)#{'name': 'Harry', 'salary': 10000}
print(help(e1))
#help() it used for getting documentation for an object including description of its attributes and methods