dic = {
    "a" : 1,#1 int type
    "b" :2,
    "c" :3
}
print("a" in dic)#True
if "a" in dic:
    print("Element is present in dictionary")

if int("1") in dic.values():# if u give "1" it will take as string so we convert it into int
    print("Element is present in dictionary") 