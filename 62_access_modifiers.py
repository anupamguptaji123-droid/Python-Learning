# Access Modifiers ऐसे नियम (conventions) हैं जो यह बताते हैं कि किसी class के variable या method को कहाँ से access किया जा सकता है।

class Student:
    def __init__(self):
        self.name = "Anupam"

s = Student()
print(s.name)

# public access :-
# ye bahar sa access hoga

# class Employee:
#   def __init__(self):
#    self.name = "anu"  #public variable

# a = Employee()
# print(a.name)


# private access :-
# ye andar sa access hoga

# class Employee:
#   def __init__(self):
#    self.__name = "anu2"  #public variable

# a = Employee()
# # print(a.__name)  #cannnot be accessed directely
# print(a._Employee__name) # can be accessed indirectly
# print(a.__dir__())  #name mangling

# protected access :-
# ye class or subclass sa access hoga (child class sa access)

class Student:
  def __init__(self):
    self._name = "anu"

  def _funName(self):  #protected method
    return "codewithHarry"  
  
class Subject(Student):   #inherited class
  pass 

obj = Student()
obj1 = Subject()
# print(dir(obj))

# calling by object of student class
print(obj._name)
print(obj._funName())

# calling by object of subject class
print(obj1._name)
print(obj1._funName())


# Name Mangling Python का एक special mechanism है, जिसमें अगर किसी class के variable या method के नाम के आगे दो underscore (__) लगाए जाते हैं, तो Python उसका नाम अपने आप बदल (mangle) देता है।
# it is used in private

# Public:-	name	कहीं से भी access कर सकते हैं
# Protected:-	_name	Class और subclass के लिए (Convention), बाहर से भी access संभव
# Private	:-__name	Name Mangling के कारण सीधे access नहीं कर सकते