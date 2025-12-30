str = "hello"
print(str)#hello
print(str[1:4])#ell [1to3] start  to end-1
print(str[:-2])#hel end-2
print(str[-1])#0 last char
print(str[-1:4])# o/p is nothing start -1 to end -1
print(str[::-1])#olleh it will reversed the string

print(str.upper())#HELLO
print(str.lower())#hello
print(str.replace("hello","Python, programming"))
#Python, programming this method replace char or word but does not change original string

str1 ="hello ,world"
print(str1.split(","))#['hello ', 'world']
print(str1.lstrip())#it will remove left side white spaces
print(str1.rstrip())#it remove right side white spaces
#this method split the string with given condition or arg and return output in list format

#removed whitespace form begning and ending
s = " python "
print(s.strip())#python removed whitespace form begning and ending

#t = "hello "harry" "#SyntaxError: invalid syntax
#becoz while defining the u cant use "" again. but we can use '' to fix we escape char \"
t = "hello \"harry\" "
print(t)#hello "harry"
print(t.startswith("h"))#True
t1 = "Converts the first \n character to upper case"
print(t1.splitlines())#['Converts the first ', ' character to upper case']

"""
Method	Description
capitalize()	Converts the first character to upper case
casefold()	Converts string into lower case
center()	Returns a centered string
count()	Returns the number of times a specified value occurs in a string
encode()	Returns an encoded version of the string
endswith()	Returns true if the string ends with the specified value
expandtabs()	Sets the tab size of the string
find()	Searches the string for a specified value and returns the position of where it was found
format()	Formats specified values in a string
format_map()	Formats specified values in a string
index()	Searches the string for a specified value and returns the position of where it was found
isalnum()	Returns True if all characters in the string are alphanumeric
isalpha()	Returns True if all characters in the string are in the alphabet
isascii()	Returns True if all characters in the string are ascii characters
isdecimal()	Returns True if all characters in the string are decimals
isdigit()	Returns True if all characters in the string are digits
isidentifier()	Returns True if the string is an identifier
islower()	Returns True if all characters in the string are lower case
isnumeric()	Returns True if all characters in the string are numeric
isprintable()	Returns True if all characters in the string are printable
isspace()	Returns True if all characters in the string are whitespaces
istitle()	Returns True if the string follows the rules of a title
isupper()	Returns True if all characters in the string are upper case
join()	Joins the elements of an iterable to the end of the string
ljust()	Returns a left justified version of the string
lower()	Converts a string into lower case
lstrip()	Returns a left trim version of the string
maketrans()	Returns a translation table to be used in translations
partition()	Returns a tuple where the string is parted into three parts
replace()	Returns a string where a specified value is replaced with a specified value
rfind()	Searches the string for a specified value and returns the last position of where it was found
rindex()	Searches the string for a specified value and returns the last position of where it was found
rjust()	Returns a right justified version of the string
rpartition()	Returns a tuple where the string is parted into three parts
rsplit()	Splits the string at the specified separator, and returns a list
rstrip()	Returns a right trim version of the string
split()	Splits the string at the specified separator, and returns a list
splitlines()	Splits the string at line breaks and returns a list
startswith()	Returns true if the string starts with the specified value
strip()	Returns a trimmed version of the string
swapcase()	Swaps cases, lower case becomes upper case and vice versa
title()	Converts the first character of each word to upper case
translate()	Returns a translated string
upper()	Converts a string into upper case
zfill()	Fills the string with a specified number of 0 values at the beginning
"""