class ParentClass:
  def parent_method(self):
    print("This is the parent method1.")

class ChildClass(ParentClass):
  def parent_method(self):
    print("Harry2")
    super().parent_method()
  def child_method(self):
      print("This is child method.2")
      super().parent_method()

child_object = ChildClass()
child_object.child_method()
child_object.parent_method()


class Employee:
  def __init__(self, name, id):
    self.name = name
    self.id = id
    
class Programmer(Employee):
  def __init__(self, name, id, lang):
    super().__init__(name, id) 
    self.lang = lang

rohan = Employee("Rohan", "789")
anu = Programmer("Anup", "8965", "python")
print(anu.name)
print(anu.id)
print(anu.lang)
