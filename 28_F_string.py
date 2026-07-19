# letter ="Hey my name is {} and I am from {}"
# country="India"
# name="Anu"
# print(letter.format(name, country))

# letter ="Hey my name is {1} and I am from {0}"
# country="India"
# name="Anu"
# print(letter.format(country, name))

letter ="Hey my name is {} and I am from {}"
country="India"
name="Anu"
print(f"Hey my name is{name} and I am from{country}")

# txt = "For only {price:.2f} dollars!"
# print(txt.format(price = 49.09999))

price = 49.0999
txt = f"For only {price:.2f} dollars!"
print(txt)

print(f"{2 * 30}")
print(type(f"{2 * 30}"))

print(f" We use f-strings like this:Hey my name is{{name}} and I am from{{country}}")

