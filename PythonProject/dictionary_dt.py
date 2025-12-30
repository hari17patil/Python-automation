dic={"a":"harish",4:"Patil"}
# dictionary is datatype whcich carry key: value pair
# it is unordered
# unique keys
#Avoid overly nested structures unless necessary{"info": {"email": "alice@example.com"}}

print(dic)#{'a': 'harish', 4: 'Patil'}
print(dic[4])#Patil
#print(dic[a])# NameError: name 'a' is not defined becoz 'a' is string
print(dic["a"])#harish

dict = {}
dict["first_name"] = "Harry" # here we are adding the value to the empty dictionary
dict["last_name"] = "Patil"
print(dict) #{'first_name': 'Harry', 'last_name': 'Patil'}