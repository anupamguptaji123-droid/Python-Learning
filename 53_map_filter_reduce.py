# +++++ Map +++++++++

# def cube(x):
#   return x * x * x
# # print(cube(2))

# l = [1, 2, 3, 4, 6]
# # newl = []
# # for item in l:
# #   newl.append(cube(item))

# # newl = list(map(cube, l))
# newl = list(map(lambda x: x*x*x, l))
# print(newl)

# # +++++++++ Filter +++++++++++++

# def filter_function(a):
#   return a>2
# newnewl = list(filter(filter_function, l))
# print(newnewl)

# +++++++++++ Reduce +++++++++++++

from functools import reduce

# List of numbers
numbers = [1, 2, 3, 4, 5]
# first 1+2 = 3  [3, 3, 4, 5] and 3+3=6 and  [6, 4, 5] and 6+4= 10 and 10+5=15 [10,5]

# Calculate the sum of the numbers using the reduce function
# def mysum(x, y):
#   return x + y
# sum = reduce(mysum, numbers)
sum = reduce(lambda x, y: x + y, numbers)

# print the sum
print(sum)

