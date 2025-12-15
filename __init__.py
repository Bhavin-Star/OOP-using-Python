'''
The __init__() Method
All classes have a built-in method called __init__(), 
which is always executed when the class is being initiated.

The __init__() method is used to 
assign values to object properties, 
or to perform operations 
that are necessary when the object is being created.


Note: The __init__() method is called automatically 
every time the class is being used to create a new object.

Without the __init__() method, 
you would need to set properties manually for each object:
'''
class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

'''name =  input("Enter name: ")
age = int(input("Enter age: "))'''

p1 = Person(name = "Utkarsh",age = 18)
print(p1.name, p1.age)
#Without using init

class Person2:
    pass

p2 = Person2()
name =  input("Enter name: ")
age = int(input("Enter age: "))

p2.name = name
p2.age = age

print(p2.name, p2.age)

