# Static Method वह method होता है जो न तो object (self) का उपयोग करता है और न ही class (cls) का। यह सिर्फ एक सामान्य (normal) function होता है जिसे class के अंदर रखा जाता है ताकि code अच्छी तरह व्यवस्थित रहे।

# इसे बनाने के लिए @staticmethod decorator का उपयोग किया जाता है।


class Math:
  def __init__(self, num):
    self.num = num

  def addtonum(self, n):
    self.num = self.num +n

  @staticmethod
  def add(a, b):
    return a + b  


# result = Math.add(1, 2)
# print(result) # output = 3

a = Math(5)
print(a.num)
a.addtonum(6)
print(a.num)

print(Math.add(7, 2))