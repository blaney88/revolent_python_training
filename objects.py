import classes as cls

#  instantiate the Rectangle class
rect = cls.Rectangle(6, 4)


print(type(rect))

# the dot notation is useed to access attributes and methods
print(rect.width)
print(rect.height)
print(rect.area())

rect.width *= 2
print(rect.area())

# internally..
print(cls.Rectangle.area(rect))

print(rect.width, "x", rect.height)
rect.scale(0.5)
print(rect.width, "x", rect.height)

# ---

r1 = cls.Rectangle(3, 2)
r2 = cls.Rectangle(3, 2)

print(r1 == r2) 
print(r1 == {"width": 3, "height": 2}) 

# ---

# the print function converts each arg to str by default
print(rect)

# ---

r1 = cls.Rectangle(3, 2)
r2 = cls.Rectangle(5, 2)
print(r1 > r2)