# variable: a name for some data stored in memory. A placeholder for information/data
# python docs tend to refer to variables as name

# store the number 1 in memory and name it x
# variables DO NOT store data; they store a reference to an object
# in memory: x ---> 1
# x is a variable/name
# = is the assignment operator
# 1 is an int literal(means a value)
x = 1

# copy the reference stored in x into y
# in memory: x ---> 1 <--- y
y = x

# this line of code has NO effect on y
x = 2

#  ---

# python is dynamically typed and stongly typed
# variables have data types
# objects have data types too
# dynamic typing means the variable type can change
# strong typing means the object type cannot change
x = "two"

# ---

# constant: a name that CANNOT be reassigned
# there are NO constants in Python!
# if you name your name in SHOUTY_CASE you are implying a constant
MAX_DELEGATES = 15

