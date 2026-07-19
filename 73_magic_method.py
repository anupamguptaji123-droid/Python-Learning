# class Employee:
#   name = "Harry"
#   def __len__(self):
#     i = 0
#     for c in self.name:
#      i = i + 1
#     return i
  
# e = Employee()
# print(e.name)
# print(len(e))


from emp import Employee
  
e = Employee("Anu")
print(str(e))
print(repr(e))
e() #for call 