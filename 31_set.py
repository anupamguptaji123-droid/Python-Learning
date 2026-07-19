# s = {2, 4, 2, 6}
# print(s)


# info = {"Carla", 19, False, 5.9, 19}
# print(info)

# anu = set()
# print(type(anu))

# for value in info:
#   print(value)


# set methods

# s1 = {1, 2, 3, 5, 6}
# s2 = {3, 6, 7}
# # print(s1.union(s2))
# s1.update(s2)
# print(s1, s2)

# cities = {"Tokyo", "Madras", "Delhi", "Barelin"}
# cities2 = {"Tokyo", "Seoul", "Kabul","Madras"}
# cities3 = cities.union(cities2)
# cities.update(cities2)
# cities3 = cities.intersection(cities2)
# print(cities3)
# cities.intersection_update(cities2)
# print(cities)
# cities3 = cities.symmetric_difference(cities2)
# cities3 = cities.difference(cities2)
# print(cities3)

# cities= {"Tokyo2", "Madras8", "Delhi", "Barelin"}
# cities2 = {"Tokyo", "Seoul", "Kabul","Madras"}
# # print(cities.isdisjoint(cities2))
# print(cities.issuperset(cities2))
# cities3 = {"Tokyo2", "Madras8"}
# print(cities.issuperset(cities3))
# print(cities3.issubset(cities))

# cities = {"Tokyo", "Madras", "Delhi", "Barelin"}
# # cities.add("Mumbai")
# cities.remove("Delhi")
# print(cities)

# cities = {"Tokyo", "Madras", "Delhi", "Barelin"}
# item = cities.pop()
# print(cities)
# print(item)

# cities = {"Tokyo", "Madras", "Delhi", "Barelin"}
# del cities
# print(cities)

# cities = {"Tokyo", "Madras", "Delhi", "Barelin"}
# cities.clear()
# print(cities)

info = {"Carla", 19, False, 5.9}
if "Carla" in info:
  print("Carla is present.")
else:
  print("Carla is absent.")