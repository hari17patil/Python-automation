import decimal

#integer to decimal

intger = 10
print(type(intger))
print(decimal.Decimal(intger))
print(type(decimal.Decimal(intger)))

#string to decimal
string = "1234566"
print(type(string))
print(decimal.Decimal(string))
print(type(decimal.Decimal(string)))