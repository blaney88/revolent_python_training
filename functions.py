# this file is a mofule - it contains function declarations 
# but does nothing
# functions: some code stored in memory
# the purpose of functions: reuse & readability

# radius is a parameter(a variable with no value)
# parameters are assigned at the point the function is called
def circumference(radius):
    import math
    return 2 * math.pi * radius

# ---

# pass by ref?

def increment(num):
    num += 1

def increment_first(nums):
    nums[0] += 1

# ---

# the function may be called with or without arg.
def decrement_first(nums, by=1):
    nums[0] -= by

# ---

def basic_stats(nums):
    # Python automatically wraps n return values in a tuple
    return min(nums), max(nums), sum(nums)