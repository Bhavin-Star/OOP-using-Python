class Person:
  species = "Human" # Class property

  def __init__(self, name):
    self.name = name # Instance property

p1 = Person("Emil")
p2 = Person("Tobias")

print(p1.name,p1.species)
print(p2.name,p2.species)

Person.species = "Homo Sapiens"

print(p1.name,p1.species)
print(p2.name,p2.species)