# container: an object that contains refs to objects of the same type (typically)
# builtin containers: list, dict, str, tuple, set
# you can make any class of object a container by implementing the appr. dunder methods

# list: indexed, ordered, duplicates, mutable

nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

first_num = nums[0]     # read (indexing)
nums[2] = 4             # write
slice = nums[2:7:1]     # slice (first = starting index, second = ending index, third = step); same as range
                        # ending index default = length of the container
                        # does slicing mutate the list? NO

slice = nums[2::]       # ending index assumed to be the length and the step assumed to be 1
slice = nums[:7:]   
slice = nums[::-1]      # take a slice with the elements in reverse

nums.append(11)         # add to the end of the list
nums.remove(5)          # remove the given value (not an index)
nums.insert(0, -1)      # insert the second arguement at the given index
last = nums.pop()       # removes the last value in a list
nums.sort()             # will work for list of int and str but not for other types (dict)

print(min(nums))        # these builtin functions work on other container types too
print(max(nums))
print(sum(nums))
print(len(nums))

# ---

# tuple: indexed, ordered, duplicates, imutable

names = ("Tom", "Dick", "Harry")

first_name = names[0]

# names[1] = "Richard"  - the refs cannot be updated

users = (
    {"username": "Tom"},
    {"username": "Dick"},
    {"username": "Harry"}
)

# users[1] = {"username": "Richard"}    # Error
users[1]["username"] = "Richard"        # OK! - the objects referenced are not themselves imutable

# ---

# str: indexed, ordered, duplicates, imutable, characters only

greeting = "Hello world"

first_character = greeting[0]
# greeting[1] = "u"             # Error
slice = greeting[2:7:1]
print(slice)

# ---

# dict: key value pairs, ordered, keys must be unique and imutable (str and int), values may be duplicated and mutable

user = {
    "username": "Tom",
    "password": "t0m"
}

username = user["username"]
print(username)
user["password"] = "T0mmy"

keys = user.keys()
values = user.values()
items = user.items()
password = user.pop("password")

# ---

# set: not indexed, not ordered, no duplicates, mutable (add and remove but not update)
# sets will only work with str and int by default

unique_nums = {1, 1, 1, 2, 2, 2, 3, 3, 3}

print(unique_nums)

unique_nums.add(4)
unique_nums.remove(2)

# ---

set1 = {1, 2, 3, 4, 5}
set2 = {3, 4, 5 ,6 ,7}

print(set1.union(set2))
print(set1 | set2)

print(set1.intersection(set2))
print(set1 & set2)

print(set1.difference(set2))

print(set1.symmetric_difference(set2))
print(set1 ^ set2)
