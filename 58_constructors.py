# construstors:- initialize or assign value to the data members of created class [ class will return none]

# self automatically call hota hai


class person:

  def __init__(self, n, o):
   print("Hey I am a person")
   self.name = n
   self.occupation = o

  def info(self):
    print(f"{self.name} is a {self.occupation}")

a = person("Anu", "student")
b = person("Divya", "HR")
# c = person(1, 2, 3) # this will give error because i have taken three synatx and we have to pass only two syntax beacaue self is passig c
# a.info()
# b.info()


# ++++++++++ Default constructor ++++++++++++++=
# :- when the constructor dosen't accept any form any arguments from object and has only one arguments, self,in the constructor, it is known as a default constructor

# example:

class person:

  def __init__(self):
   print("Hey I am a person")

a = person()