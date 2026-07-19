# def average(a, b):
#   print("The average is ", (a+b)/2)

# average(8, 2)  

# def average(a=9, b=1):
#   print("The average is ", (a+b)/2)

# average()  
# average(3,5)  
# average(3)  

# def name(fname, mname= "Anu", lname = "Gupta"):
#   print("Hello", fname, mname, lname)

# # name("Amy")  
# name("Amy", "Agrawal")  


# average(b= 9, a=21)  #order arumgment

# def average(a, b, c=1):
#   print("The average is ", (a+b+c)/2)
# average(3, 6)   #required argument


# variable argument

def average(*numbers):
  # print(type(numbers))
  sum = 0
  for i in numbers:
    sum = sum + i
  # print("Average is : ", sum / len(numbers))
  
# average(5, 6)
# average(5, 6, 2)


# def name(**name):
#   print(type(name))
#   print("Hello,", name["fname"], 
# name["mname"], name["lname"])
  
# name(mname="anup", lname="banaras", fname="james")

  # return 7
  return sum / len(numbers)


c = average(5, 6, 7, 1)
print(c)