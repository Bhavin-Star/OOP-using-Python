class Person:
    def __init__(self,name,age,college):
        self.name = name
        self.age = age
        self.college = college

    def greet(self):
        print("Hello! My name is " + self.name)
        print("My age is " + str(self.age))
        print("I am from " + self.college)

p1 = Person(name='Bhavin Shah', age=19, college="IIT Dhanbad (ISM)")
p1.greet()