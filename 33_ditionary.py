dic = {
  "Anu": "Human being",
  "Spoon": "Object"
}

# print(dic["Anu"])

# dic = {
#   455: "Anu",
#   78: "Neha",
#   464: "Suman",
#   425: "Noni"
# }
# print([78])

# info = {'name':'Anu', 'age':'20', 'eligible':True}
# print(info)
# print(info['name'])
# print(info['name2'])  # this will show error
# print(info.get('name'))
# print(info.get('name2'))  # this will show none

# for key in info.keys():
#   # print(info[key])
#   print(f" The value corresponding to the key {key}is {info[key]}")


# print(info.items())
# for key, value in info.items():
#   print(f" The value corresponding to the key {key}is {value}")


ep1 = {133: 56, 124: 78, 456: 78, 222: 67}
ep2 = {228: 65, 788: 90}

# ep1.update(ep2)
# ep1.clear()
# print(ep1)
# empt = {}
# print(empt)
# ep1.pop(133)
ep1.popitem()
# del ep1
del ep1[133]
print(ep1)
