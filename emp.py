class Employee:
  def __init__(self, name):
    self.name = name

  def __len__(self):
    i = 0
    for c in self.name:
     i = i + 1
    return i
  

  # ++++++++++++ str method +++++++++++++++
  def __str__(self):
    return f"The name of the employee is {self.name} str"
  
  # def __repr__(self):
  #   return f"The name of the employee is {self.name} repr"

  # ++++++++++++ repr method +++++++++++++

  def __repr__(self):
    return f"Employee('{self.name}')"
  
  # +++++++++++ call method ++++++++++++++
  
  def __call__(self):
    print("Hey I am good")