# l =[3, 5, 6]
# print(l)
# print(type(l))

# marks = [3, 5, 6]
# marks = [3, 5, 6, "anu", True]
marks = [3, 5, 6, "anu", True, 7, 9, 2]
# print(marks)
# print(type(marks))
# print(marks[0])
# print(marks[1])
# print(marks[2])
# print(marks[3])
# print(marks[4])
# print(marks[5])  #error

# print(marks[-3])  #negative index
# print(marks[len(marks)-3]) #positive index
# print(marks[5-3])  #positive index
# print(marks[2]) #positive index

# if 7 in marks:
#   print("yes")
# else:
#   print("no")


# if "anu" in marks:
#   print("yes")
# else:
#   print("no")

# # if "6" in marks:  # this will ie no
# if 6 in marks:
#   print("yes")
# else:
#   print("no")

# # same thing will apply for strings
# if "nu" in  "anu" :
#   print("yes")
# else:
#   print("no")


# print(marks)
# print(marks[:])
# print(marks[1:])
# print(marks[-1:])  # it means 4 no, pa jo hai wo print hoga
# print(marks[1:4])  # 4 no, will not include
# print(marks[1:8:3])
# print(marks[1:8:3])

# lst = [i for i in range(4)]
# lst = [i*i for i in range(4)]
# print(lst)

# lst = [i*i for i in range(10) if i%2 == 0]
# print(lst)

# ++++++++++++++++ list method +++++++++++++++

l = [1, 3, 4, 6]
print(l)
# l.append(7)
# l.sort()
# l.sort(reverse = True)
# l.index(1)
# print(l.index(4))
# print(l.count(4))
# m = l
# m = l.copy()
# # m[1] = 0  #dont use this type
# m[0] = 0
# l.insert(1, 899)
m = [900, 1000, 1100]
k = l + m
print(k)
# l.extend(m)
print(l)

