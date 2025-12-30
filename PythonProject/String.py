str = "HarishSanjiv.Patil"

print(str[1])#a
print(str[0:6])# getting sub string form main string using slcing
str1 = "@apexon.com"
print(str+str1)#concatenate the 2 string op HarishSanjiv.Patil@apexon.com
str2 = "Sanjiv"
print(str2 in str)#op-true use to do validated string is present inside main string

var= str.split(".")# split method split string using on value which we given as argument
print(var)#['HarishSanjiv', 'Patil'] here list will created

str3 = "   harry  "
print(str3.strip())#strip is method which remove white spaces which in present in in starting and end
print(str3.lstrip())#it will remove left side white spaces harry
print(str3.rstrip())#it remove right side white spaces   harry
