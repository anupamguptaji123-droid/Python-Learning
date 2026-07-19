# a = int(input("Enter your age :"))
# print("Your age is :", a)

# # coditional operators
# # >, <, >=, <=, ==, !=
# # print(a > 18)
# # print(a == 18)
# # print(a <= 18)
# # print(a != 18)

# if(a>18):
#   print("You can drive")
#   print("yes")
# else:
#   print("You cannot drive")
#   print("No")
# # print("yay!")
#   print("yay!")
  

# applePrice = 210
# budget = 200
# if(applePrice <= budget):
#   print("Alexa, add 1 kg Apples to the cart.")
# else:
#   print("Alexa, do not add Apples to the cart.")

# applePrice = 10
# budget = 200
# if(budget):
#   print("Alexa, add 1 kg Apples to the cart.")
# elif (budget - applePrice >70):
#   print("Its okay you can buy") 
# else:
#   print("Alexa, do not add Apples to the cart.")



# # ElIf 

# num = int(input("Enter the vlaue of num: "))
# if (num < 0):
#   print("Number id negative.")
# elif (num == 0):
#   print("Number is Zero.")
# elif ( num == 999):
#   print("Number is Special.")
# else:
#   print("Number is positive.")

# print("I am happy now")  


# Nested If

num = 18 
if (num < 0):
  print("Number is negative.")
elif (num > 0):
  if (num <= 10):
     print("Number is between 1-10")
  elif (num > 10 and num <= 20):
    print("Number is between 11-20")
  else:
     print("Number is greater than 20")
else:
  print("Number is zero")