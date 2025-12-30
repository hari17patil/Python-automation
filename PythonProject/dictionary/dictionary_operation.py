dic = {
    "model" : "Car",
    "brand" : "Toyota",
    "year" : 2020,
    "color" :["red","blue","green"]
}
print(type(dic))

print(dic["model"])#Car

print(dic.get("brand"))#Toyota

print(len(dic))#3

#The values in dictionary items can be of any data type:

# "color" :["red","blue","green"]
print(dic["color"])#['red', 'blue', 'green']
print(dic["color"][1])#blue

#dict() constructor also can be used to create dictionaries
thisdict= dict(name = "harish", age= 24, city= "pune")
print(thisdict)
print(type(thisdict))#<class 'dict'>

print(thisdict.keys())#dict_keys(['name', 'age', 'city'])

print(thisdict.values())#dict_values(['harish', 24, 'pune'])

x= thisdict.items()
print(x)#dict_items([('name', 'harish'), ('age', 24), ('city', 'pune')])
thisdict["age"]= 25
print(x)#dict_items([('name', 'harish'), ('age', 25), ('city', 'pune')])

thisdict.update({"age":26})#updating value of age key
print(thisdict)#{'name': 'harish', 'age': 26, 'city': 'pune'}
thisdict.update({"country": "India"})#adding new key value pair
print(thisdict)#{'name': 'harish', 'age': 26, 'city': 'pune', 'country': 'India'}

thisdict.pop("city")#removing key city/method removes the item with the specified key name:
print(thisdict)#{'name': 'harish', 'age': 26, 'country': 'India'}
thisdict.popitem()#removes the last inserted key-value pair
print(thisdict)#{'name': 'harish', 'age': 26}

#thisdict.clear()#removes all the elements from the dictionary
#print(thisdict)#{}

del thisdict["age"]
print(thisdict)#{'name': 'harish'}
del thisdict##deletes the dictionary completely
#print(thisdict)#NameError: name 'thisdict' is not defined

thisdict ={"name": "harish", "age":24, "city":"pune"}
#thisdict = disct#NameError: name 'disct' is not defined. Did you mean: 'dict'?
mydict =thisdict.copy()#copying dictionary
print(mydict)#{'name': 'harish', 'age': 24, 'city': 'pune'}
mydic = dict(thisdict)#another
print(mydic)#{'name': 'harish', 'age': 24, 'city': 'pune'}

dict1 ={
    "parent1": {
        "father": "Sanjiv",
        "age" :54,
        "city" : "Pune"
    },
    "parent2" :{
        "mother": "sangita",
        "age" :50,
        "city" : "Pune"
    }
}
print(dict1)#{'parent1': {'father': 'Sanjiv', 'age': 54, 'city': 'Pune'}, 'parent2': {'mother': 'sangita', 'age': 50, 'city': 'Pune'}
print(dict1["parent1"])#{'father': 'Sanjiv', 'age': 54, 'city': 'Pune'}
print(dict1["parent1"]["father"])#Sanjiv

for x, obj in dict1.items():
    print(x)#parent1 and parent2
    for y in obj:
        print(y, ":", obj[y])#parent1 details and parent2 details
"""
o/p-->
parent1
father : Sanjiv
age : 54
city : Pune
parent2
mother : sangita
age : 50
city : Pune"""
x = ('key1', 'key2', 'key3')
y = 0
this = dict.fromkeys(x, y)# method returns a dictionary with the specified keys and the specified value.
print(this)#{'key1': 0, 'key2': 0, 'key3': 0}

car = {
  "brand": "Ford",
  "model": "",
  "year": 1964
}

obj = car.setdefault("model", "Bronco")#The setdefault() method returns the value of the item with the specified key.
print(car)#{'brand': 'Ford', 'model': 'Bronco', 'year': 1964}
print(obj)#Mustang 
x1 = car.setdefault("color", "White")
print(x1)#White
print(car)#{'brand': 'Ford', 'model': 'Bronco', 'year': 1964, 'color': 'White'}

"""
Method	Description
clear()	Removes all the elements from the dictionary
copy()	Returns a copy of the dictionary
fromkeys()	Returns a dictionary with the specified keys and value
get()	Returns the value of the specified key
items()	Returns a list containing a tuple for each key value pair
keys()	Returns a list containing the dictionary's keys
pop()	Removes the element with the specified key
popitem()	Removes the last inserted key-value pair
setdefault()	Returns the value of the specified key. If the key does not exist: insert the key, with the specified value
update()	Updates the dictionary with the specified key-value pairs
values()	Returns a list of all the values in the dictionary
"""
