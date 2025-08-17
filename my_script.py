# script: a Python file that does something when you run it
# where does Python look for modules by default?
# - the current directory
# - the locations specified in sys.path
# - the locations specified by the PYTHON/PATH environment variable 

# sys is a standard library module
import sys

# sys.path is a list of locations that python looks for modules
for path in sys.path:
    print(path)

# ---

# import my_module_1

# my_module_1.hello()
# book = my_module_1.Book("The Gruffalo", "Donaldson")

# hello = "Hello world"

# don't import like this because you may inadvertantly overwrite existing names (namespace pollution)
# from my_module_1 import *

# print(hello)
# hello()
# book = Book("The Gruffalo", "Donaldson")

import my_module_1 as mm1

mm1.hello()
book = mm1.Book("The Gruffalo", "Donaldson")

# ---

# some conventions dictate that packages should be organised as per your domain name in reverse, e.g. uk.co.barclays
# the root packae must be in one of the locations in which python looks for modules
import my_package.my_module_2 as mm2

mm2.goodbye()

print(mm2.circumference(5))



