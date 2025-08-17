# module: a Python file that contains function and class declarations only
# a module contains reusable components (functions and classes)
# modules are typically imported into scripts and other modules
# modules should be easy to test

# always ask yourself am I coding a module or am I coding a script? important to seperate the two


def hello():
    print("Hello")

def circumference(radius):
    import math
    return 2 * math.pi * radius

class Book:

    def __init__(self, title, author):
        self.title = title
        self.author = author

# in general DON'T mix module code with script code
# BUT if you must...
# every module has a __name__ attribute
# if the module is imported its __name__ is the module name without the extension, e.g. my_module_1
# if the module ia executed its __name__ is __main__

if __name__ == "__main__": # have to add this
    radius = input("Enter a radius:")
    radius = float(radius)
    print(f"The circumference of a circle with a radius of {radius} is {circumference(radius)}")