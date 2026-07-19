# x = 4
# print(x)

# def hello():
#   x = 5
#   print(f"The local x is {x}")
#   print("Hello Anu")

# print(f"The global x os {x}")
# hello()
# x = 5
# print(f"The global x is {x}")

# +++++++++++++++++++++

x = 10  #global variable

def my_function():
  y = 5  # local variable
  print(y)

my_function()
print(x)
# print(y)  #this will cause error  because y is a local variable and is not accesible outside of the function

# +++++++++++++

x = 10  #global variable

def my_function():
  global x
  x = 4
  y = 5  # local variable
  print(y)

my_function()
print(x)



