class Myclass:
    x=5
    y=6

p1 = Myclass()
print(p1.x)

p2 = Myclass()
print(p2.x)

p3 = Myclass()
print(p3.y)
print(p3.x)

del p1
del p2
del p3


