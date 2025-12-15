class Calculator():
    def add(self,a,b):
        return a+b
    
    def subtract(self,a,b):
        return a-b
    
    def multiply(self,a,b):
        return a*b
    
    def divide(self,a,b):
        return a/b
    
a = int(input("Enter the 1st no: "))
b = int(input("Enter the 2nd no: "))


p1 = Calculator()

print(p1.add(a,b))
print(p1.subtract(a,b))
print(p1.multiply(a,b))
print(p1.divide(a,b))
print()

class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

  def celebrate_birthday(self):
    self.age += 1
    print(f"Happy birthday! You are now {self.age}")

p1 = Person("Linus", 25)
p1.celebrate_birthday()
p1.celebrate_birthday()