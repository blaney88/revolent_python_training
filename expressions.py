# expression: a statement that yields a new value, e.g. x + y
# operator: a symbol/keyword that dictates the type of operation
# operand: a literal/variable being operated upon

# four categories of operator: arithmetic, relational, logical, assignment

# arithmetic
print(4 ** 2)           # to the power of (exponent)
print(9 % 2)            # remainder (modulus)
print(9 // 4)           # floor division (the fractional part is truncated)

# relational
print([] == [])         # equality of (in Java it's a test for equality of reference)
print(2 in [1, 2, 3])   # membership test (is 2 in a list comprising 1, 2, 3)(this example would be True)
print("e" in "hello")
print(1 in {"x": 1})    # False: checks dict keys by default
print([] is [])         # equality of reference(this would be false, two diffrent list objects)

# logical should return one or the other operands
# AND:
# - if the thing on the left is truthy the thing on the right is returned
# - if the thing on the left is falsy then is is returned
# OR:
# - if the thing on the left is truthy then it is returned
# - if the thing on the left is falsy the thing on the right is returned
print(True and True)
print(True or False)
print(1 and 0)          # 0
print("" and 1)         # ""
print(1 or 0)           # 1
print("" or 1)          # 1

# assignment 
x = 1
x = x + 1
x += 1                 # equivalent to the line above

# order of precedence
# BO-DM-AS is part of it
# 1. aithmetic (incl. BO-DM-AS)
# 2. relational
# 3. logical
# 4. assignment
result = (2 + 1) * 4   # = 12

# when python is confronted with two ops at the same level in the precedence table it evaluates the left-most one first
result = 5 > 2  ** 2 and not 1 - 5 % 2
result = 5 > 4 and not 1 - 5 % 2
result = 5 > 4 and not 1 - 1
result = 5 > 4 and not 0
result = True and not 0
result = True and True
result = True


# ----

# Python permits operator overloading which can make it very hard to reason about
# every operators behaviuour can be made dependant on the type of data being operated upon
print(False > True)
print("Hello" > "Hullo")
print([1 , 2, 3] + [4, 5, 6])
print([] == False)

x = 1
y = 2
print(x + y) # internally...
print(x.__add__(y))