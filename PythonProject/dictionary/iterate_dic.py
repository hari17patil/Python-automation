d = {
    "a": {9:3,5:5,6:6},
    "b": 2,
    "c" : 3
    }
for  key in d.keys():
    if key == "a":
        for k, v in d[key].items():
            print(k, ":", v)