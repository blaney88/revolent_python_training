# seven builtin data types you should memorise: bool, int, float, str, list, dict, None

# bool is a number type
is_employed = True

# type function, useful to find out what type an object is
print(type(is_employed))

# int
num_delegates = 15
big_number = 1_000_000

# binary, octal and hex (all int types)
binary = 0b11 #3
octal = 0o11 #9
hex = 0x11 #17

# float
measurement = 12.75
scientific = 150e-2

# BEWARE floats are nototriously imprecise
print(0.1 * 3)
print(1 / 3)

# str (is a container; like a list of characters)
city = "Glasgow"
city = 'Glasgow'

# list
numbers = [1, 2, 3]
second_number = numbers[1] # read operation
numbers[2] = 4 # write operation

# dict
# keys must be unique
# keys must be imutable so str or int
# DON'T use floats as keys
user = {"username": "fred", 
       "password": "fr3ddy"
}

username = user["username"] # read
user["password"] = "fr3d" # write

# list or dict?
# if the values are of different types you probably want a dict
# if you need to extract individual values you probably want a dict
# if the thing is singular it's a dict
# if the thing is plural it's a list

# None
bonus = None

# ---

# type conversion: is to create a new object of a different type from the existing one
num = "42"
print(type(num))

# int is a class
#  we are creating a new int objext using some existing object
num = int(num)
print(type(num))

# truthy and falsy 
# everything can be converted to boolean
# truthy: a value that when converted to  bool is True
# falsy: a value that when converted to bool is False
# falsy: 0, -0, """, [], {}, None
# python will often automatically convert to bool