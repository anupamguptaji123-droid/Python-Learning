# +++++++++++++++++ class +++++++++++++++++

# [Blueprint] or Class
class Person:
  name = "Anu"
  occupation = "student" 
  networth = 0
  def info(self):
    print(f"{self.name} is a {self.occupation}")

# +++++++++++ [object] ++++++++++++++
a = Person()
b = Person()
c = Person()

# a.name = "Tom"
# a.occupation ="Minster"
b.name = "kitty"
b.occupation ="HR"
c.name = "harry"
c.occupation ="coder"

# print(a.name, a.occupation)

a.info()
b.info()
c.info()

# Self:- wo object jiska liye ye method call kiye ja raha hai

