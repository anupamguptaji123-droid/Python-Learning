# a = input("Enter the number: ")
# print(f"Multiplication table of  {a} is: ")

# for i in range(1, 11):
#    print(f"{int(a)} x {i} = {int(a)*i}")

# print("Some lines of code")
# print("End of program")

# a = input("Enter the number: ")
# print(f"Multiplication table of  {a} is: ")
# try:
#   for i in range(1, 11):
#    print(f"{int(a)} x {i} = {int(a)*i}")
# except Exception as e:
#   print("Invalid input!")

# print("Some lines of code")
# print("End of program")

# try:
#   num = int(input("Enter the number: "))
# except ValueError:
  # print("Number entered is not an integer.")

try:
  num = int(input("Enter the number: "))
  a = [6, 3]
  print(a[num])
except ValueError:
  print("Number entered is not an integer.")
except IndexError:
  print("Index error occurred.")
