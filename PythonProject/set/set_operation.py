s ={1,2,3,4,5,6,6}
print(s)#{1, 2, 3, 4, 5, 6} here duplicate are not allowed so it got ignore

s1 ={True, 1}
print(s1)# The values True and 1 are considered the same value in sets, and are treated as duplicates:

s2 ={False,0}
print(s2)#False and 0 is considered the same value:

print(len(s))#6 0-5

#Set items can be of any data type:
set1 = {"apple", "banana", "cherry"}
set2 = {1, 5, 7, 9, 3}
set3 = {True, False, False}

thisset=set(("Harish",24,"pune"))# # note the double round-brackets
print(thisset)

for i in set1:
    print(i)

print("banana" in set1)#true
print("banana" not in set1)#false

#Once a set is created, you cannot change its items, but you can add new items.
set1.add("orange")
print(set1)
#{'cherry', 'orange', 'banana', 'apple'} its random becoz set is unordered so intersion also happen random


#The object in the update() method does not have to be a set,
#it can be any iterable object (tuples, lists, dictionaries etc.).
set4={"a", "b","c"}
mylist=["d","e"]
set4.update(mylist)
print(set4)#{'d', 'a', 'c', 'e', 'b'}

set4.remove("b")
print(set4)#{'d', 'a', 'c', 'e'}

set4.discard("c")
print(set4)#{'d', 'a', 'e'}

set4.pop()#it remove random element form set
print(set4)#{'a', 'd'}

set4.clear()#clear all data from set
print(set4)#set()

del set4#this will delete set4
#print(set4)
# NameError: name 'set4' is not defined

#union() '|'operator
st1={1,2,3,4,5,6}
st2={7,8,6,1}
st3=st1.union(st2)
print(st3)#{1, 2, 3, 4, 5, 6, 7, 8}

st4=st1 | st2 | st3#with union operator
print(st4)#{1, 2, 3, 4, 5, 6, 7, 8}

#intersection() '&'operator keep only duplicate
st3=st1.intersection(st2)
print(st3)#{1, 6}

st4=st1&st2
print(st4)#{1, 6}

#intersection_update() it update original set
#st1.intersection_update(st2)
#print(st1)#{1, 6}

#difference() '-'operator
#method will return a new set that will contain only the items from the first set that are not present in the other set.
st3=st1.difference(st2)
print(st3)#{2, 3, 4, 5}

st4=st1-st2
print(st4)#{2, 3, 4, 5}

#difference_update()
#st1.difference_update(st2)
#print(st1)#{2, 3, 4, 5}

#symmetric_difference() "^"operator
# method will keep only the elements that are NOT present in both sets.

st3=st1.symmetric_difference(st2)
print(st3)#{2, 3, 4, 5, 7, 8}

st4=st1^st2
print(st4)#{2, 3, 4, 5, 7, 8}

# symmetric_difference_update() 
# method to keep the items that are not present in both sets:
st1.symmetric_difference_update(st2)
print(st1)#{2, 3, 4, 5, 7, 8}


#frozeset
#Like sets, it contains unique, unordered, unchangeable elements.
#Unlike sets, elements cannot be added or removed from a frozenset.
x = frozenset({"apple", "banana", "cherry"})#frozenset({'cherry', 'banana', 'apple'})

#display x:
print(x)

#display the data type of x:
print(type(x))#<class 'frozenset'>

"""

Method	Shortcut	Description
add()	 	Adds an element to the set
clear()	 	Removes all the elements from the set
copy()	 	Returns a copy of the set
difference()	-	Returns a set containing the difference between two or more sets
difference_update()	-=	Removes the items in this set that are also included in another, specified set
discard()	 	Remove the specified item
intersection()	&	Returns a set, that is the intersection of two other sets
intersection_update()	&=	Removes the items in this set that are not present in other, specified set(s)
isdisjoint()	 	Returns whether two sets have a intersection or not
issubset()	<=	Returns True if all items of this set is present in another set
 	<	Returns True if all items of this set is present in another, larger set
issuperset()	>=	Returns True if all items of another set is present in this set
 	>	Returns True if all items of another, smaller set is present in this set
pop()	 	Removes an element from the set
remove()	 	Removes the specified element
symmetric_difference()	^	Returns a set with the symmetric differences of two sets
symmetric_difference_update()	^=	Inserts the symmetric differences from this set and another
union()	|	Return a set containing the union of sets
update()	|=	Update the set with the union of this set and others
"""

