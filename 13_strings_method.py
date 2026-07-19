#string are unmutable

a = "Anu!!!"
print(len(a))
print(a.upper())
print(a.lower())
print(a.rstrip("!"))
print(a.replace("Harry","John"))
print(a.split(" "))
blogHeading = "introduction to js"
print(blogHeading.capitalize())

str1 = "Welcome to the console!!"
print(len(str1))
# print((str1.center(50)))
print(len(str1.center(50)))
print(a.count("Anu"))

str1 = "Welcome to the console !!!"
print(str1.endswith("!!!"))

str1 = "Welcome to the console !!!"
print(str1.endswith("to", 4, 10))

str1 = "He's name is Dan. He is an honest man."
print(str1.find("is"))

print(str1.find("ishh"))
# print(str1.index("ishh"))  #this will give error

str1 = "WelcomeToTheConsole"
print(str1.isalnum())
str1 ="Welcome"
# str1 ="Welcome00"
print(str1.isalpha())

str1 = "hello world"
print(str1.islower())

str1 = "We wish you a Merry Christmas"
# str1 = "We wish you a Merry Christmas\n"
print(str1.isprintable())

str1 = "              "  # using spacebar
print(str1.isspace())
str2 =" "                #using tab
print(str2.isspace())

str1 = "Worls Health Organization"
print(str1.istitle())

str2 = "To kill a Mocking bird"
print(str2.istitle())

str1 ="Python is a Interpreted Language"
print(str1.startswith("Python"))

str1 = "Python is a Interpreted Language"
print(str1.swapcase())

str1 = " His name is Fan. Dan is a honest man."
print(str1.title())


