# object: 
# - a group of related variables (attributes) and functions (methods)
# - an instance of a class
# - all objects have a type (the class)

# class:
# - a specification of the attributes amd methods objects of a given type will have
# - a blueprint/template for creating objects
# - a data type

class Rectangle:

    # dunder = double underscore
    # dunder attributes and methods are for internal use
    # NEVER access a dunder attritbute/method
    # __new__ is called first and it creates an empty object
    # __init__ is called second and is pase the empty object created by __new__
    # the param. self refers to the object created by __new__
    # python will pass a ref to the object in question to every method as the first arg.
    def __init__(self, width, height):
        self.width = width
        self.height = height
        # derived values should NOT be attributes
        # self.area = 24

    # methods should use the attributes
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2* (self.width + self.height)
    
    def scale(self, factor):
        self.width *= factor
        self.height *= factor

    # this method is called by python when we use == on a Rectangle object
    def __eq__(self, other):
        if type(other) == Rectangle:
            return self.width == other.width and self.height == other.height
        else:
            return False
        
    def __gt__(self, other):
        if type(other) == Rectangle:
            return self.area() > other.area()
        else:
            return False
        
    # this method is called when we convert a Rectangle to a str
    def __str__(self):
        return f"Rectangle=[width={self.width}, height={self.height}]"

