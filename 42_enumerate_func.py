marks = [12, 34, 56, 6, 78, 98, 4, 1]

# index = 0
# for mark in marks:
#   print(mark)
#   if(index == 3):
#     print("Anu, awesome!")
#   index +=1

# for index, mark in enumerate(marks):
#   print(mark)
#   if(index == 3):
#     print("Anu, awesome!")

for index, mark in enumerate(marks, start=1):
  print(mark)
  if(index == 3):
    print("Anu, awesome!")
