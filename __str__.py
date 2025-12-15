class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

  def __str__(self):
    return f"{self.name} ({self.age})"
# f is  ussed for forrmatting text and {} treats everything inside as python codes
p1 = Person("Tobias", 36)
print(p1)

# if we remove def __str__ it will show an error


class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

  def get_info(self):
    return f"{self.name} is {self.age} years old"

p1 = Person("Lukas", 28)
print(p1.get_info())