ItemInCart =0
#created automation script select item
if ItemInCart != 2:
    raise Exception("Iteams are not selected")#Exception: Iteams are not selected
"""here 'raise' Exception keyword is used for throwing the exceptions in python"""
assert(ItemInCart == 2)#AssertionError
# assert is method in selenium it should always true if it false throws the assertion error