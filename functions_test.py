import functions as fn

# 5 is an arguement
# 5 will be assigned to the parameter radius
circ = fn.circumference(5)
print(circ)

# ---

num = 1
# we're NOT passing an object; we're passing a copy of the ref. to the object
# int objects are immutable - theres nothing the function can do to modify num
fn.increment(num)
print(num) # 1

nums = [1]
# list objects are mutable - the function may modify the object ref'd by nums
fn.increment_first(nums)
print(nums) # [2]

# ---

# if you name your args you can pass them in any order
fn.decrement_first(by=2, nums=nums)

# ---

# stats is a tuple
stats = fn.basic_stats([1, 2, 3, 4])

# Python will automatically unpack an indexed container(list, tuple, str)
smallest, biggest, total = fn.basic_stats([1, 2, 3, 4])