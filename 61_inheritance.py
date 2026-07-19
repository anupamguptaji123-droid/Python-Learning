# when a class derives from another class> The child class will inheriet all the public and protected properties and methods from the parent class in additons it can have its own properties and methods.

# Inheritance का मतलब है कि एक Class दूसरी Class के गुण (Attributes) और कार्य (Methods) को प्राप्त (Inherit) कर सकती है।

# सरल शब्दों में:

# एक नई Class, पुरानी Class की Properties और Methods का उपयोग कर सकती है, बिना उन्हें दोबारा लिखे।

# Parent class
class Employee:
  def __init__(self, name, id):
    self.name = name
    self.id = id

  def showdetails(self):
    print(f"The name of Employee: {self.id} is {self.name}")
    
# child class
class Programmer(Employee):
  def showLanguage(self):
    print("The default language is Python")

e1 = Employee("Anu", 200)
e1.showdetails()
e2 = Programmer("Harry", 400)
e2.showdetails()
e2.showLanguage()