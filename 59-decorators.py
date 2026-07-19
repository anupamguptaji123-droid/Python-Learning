# Decorators :- 
# A decorators is a function a that takes another function as an arguments and returns a new function that modifies the bheaviour of the orginal function The new function is often refered to as decorated function.

# def greet(fx):
#   def mfx():
#     print("Good Morning")
#     fx()
#     print("Thanks for using this function")
#   return mfx
  
# @greet
# def hello():
#   print("Hello World")

# def add(a, b):
#   print(a+b)

# # greet(hello)()
# hello()  


#  always or pratical use case
# if you want to print add [a,b] function then we have to use this type of method 

def greet(fx):
  def mfx(*args, **kwargs):
    print("Good Morning")
    fx(*args, **kwargs)
    print("Thanks for using this function")
  return mfx


def hello():
  print("Hello World")

# @greet
def add(a, b):
  print(a+b)

greet(add)(1, 2)
# add(1,2)

