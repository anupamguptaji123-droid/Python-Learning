# Instance Variable: A variable that belongs to an object. Each object has its own copy of the variable, and it is created using self.
# Class Variable: A variable that belongs to the class and is shared by all objects. It is declared inside the class but outside all methods.


class Employee:
  companyName = "Apple"   #class variable
  noOfEmployee = 0
  def __init__(self, name):
    self.name = name    #instance variable
    self.raise_amount = 0.02
    Employee.noOfEmployee += 1

  def showDetails(self):
    print(f"The name  of the Employee is {self.name} and the raise amount in {self.noOfEmployee} sized {self.companyName} is {self.raise_amount}")

# Employee.showDetails(emp1)
emp1 = Employee("Anu")
emp1.raise_amount = 0.4
emp1.companyName = "Apple India"
emp1.showDetails()
Employee.companyName = "Google"
print(Employee.companyName)

emp2 = Employee("Rohan")
emp2.companyName = "Nestle"
emp2.showDetails()


# Instance Variable	           Class Variable
# Belongs to an object (instance).	Belongs to the class.
# Created using self.	Created directly inside the class, outside methods.
# Each object has its own copy.	Shared by all objects.
# Changes affect only one object.	Changes affect all objects (unless overridden).
# Examples: name, age, roll_no	Examples: college, company, country