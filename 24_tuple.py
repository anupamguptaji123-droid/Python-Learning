# tup = (1,  5, 6)
tup = (1,)  
 #cannot change value in tuple and in list we can chage our value see example
tup= (1, 4, 6, 6, 7)
tup= (1, 4, 6, 9, 7, "anu", True)
# tup= [1, 4, 6, 6, 7]   #  if we use big bracket then it is called list
# tup[0] = 90  # it will show error in tuple 
# print(type(tup), tup)
# print(tup[0])
# print(tup[1])
# print(tup[2])
# print(tup[3])
# print(tup[4])
# # print(tup[34])  #it will show error because this is not exists
# print(tup[-1])

# if 7 in tup:
#   print("yes 7 is present in this tuple")
# tup2 = tup[1:4]
# print(tup2)

 # +++++++++++++++++ tup methods +++++++++++++++

# countries = ("Spain", "Italy", "india", "Engaland", "Germany")
# temp = list(countries)
# temp.append("Russia")  #add iteem
# temp.pop(3)            #remove item
# temp[2] = "Finland"         #change item
# countries = tuple(temp)
# print(countries)

# countries = ("Spain", "Italy", "india", "Engaland", "Germany")
# countries2 = ("Vietnam", "India", "Asia")
# southEastAsia = countries + countries2
# print(southEastAsia)

tuple1 =(0, 1, 2, 3, 2, 4, 2, 1, 4, 3) 
# res = tuple1.count(3)
# res = tuple1.count(0)
# res = tuple1.index(3)
# res = tuple1.index(3, 4, 8)
res = len(tuple1)
# print('Count of 0 in tuple1 is:', res)
print('Count of 3 in tuple1 is:', res)