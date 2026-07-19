# A class method in Python is a method that is bound to the class, not to an instance (object). It is defined using the @classmethod decorator and takes cls as its first parameter instead of self.


class Employee:
  company = "Apple"
  def show(self):
    print(f"The name is {self.name} and company is {self.company}")

  @classmethod
  def changeCompany(cls, newCompany):
    cls.company = newCompany

e1 = Employee()
e1.name = "Anu"
e1.show()
e1.changeCompany("Tesla")
e1.show()
print(Employee.company)