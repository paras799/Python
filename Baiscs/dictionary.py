dict = {1:10,2:2,"3":3}

print(dict["3"])
del dict["3"]

print(dict)

for i in dict:
    print( i ,":", dict[i])

print(dict.get(5))

print(dict.keys())
print(dict.values())
print(dict.items())
# print(dict.pop(1))

key,val = dict.popitem()

print(key,val)