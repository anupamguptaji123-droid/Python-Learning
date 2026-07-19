# +++++++++++++ dir method +++++++++++

# x = (1, 2, 3)  #tuple
x = [1, 2, 3]  #list
print(dir(x))
print(x.__add__)
# print(x.__addd__)  #this will give error beacuse this is nit any method under dir

# ++++++++++++++ dict method ++++++++++

class person:
  def __init__(self, name, age):
    self.name = name
    self.age = age
    self.version = 1

p = person("John", 30)
print(p.__dict__)

# +++++++++ Help method +++++++++++
#  ye help krta  us class ka bare batna jo aap run krta ho
class person:
  def __init__(self, name, age):
    self.name = name
    self.age = age
    self.version = 1

p = person("John", 30)
print(p.__dict__)

print(help(str)) 
print(help(person))
