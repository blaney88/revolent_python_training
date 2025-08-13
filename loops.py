# two types: while and for

names = ["Adam", "Amy", "Caelyb", "Conner", "Curtis"]

index = 0
while index < len(names):
    print(names[index])
    index += 1

#  or...
for name in names:
    print(name)

# how to iterate an arbitrary number of times
iterations = 10
count = 0
while count < iterations:
    print("Hello")
    count +=1

# the range function returns a Range object
# it can accept 1, 2 or 3 arguements(args)
# 1. starting index (incl.); default = 0
# 2. ending index (excl.)
# 3. step; default = 1
# if you pass in one number it is the ending index
# if you pass in two numbers it is the starting and ending indexes
# variables that are not used in conventionally named _
for _ in range(10):
    print("Hello")

for num in range(10, 20, 2):
    if num == 16:
        continue # skip ahead to next iteration
    print(num)

# ---

while True:
    count += 1
    num = input("Enter a number between 1 and 10: ")
    num = int(num)
    if num >= 1 and num <= 10:
        print(num)
        break # break should only be used wihin loops and nowhere else

else:
    # under what circumstances will this block be executed?
    # this block will be excuted only if the loop exits normally
    # can't happen in this particular case
    pass


# import random

# magic_number = random.randint(1, 10)
# num_guesses = 0
# while num_guesses < 3:
#     guess = input("Guess the magic number between 1 and 10: ")
#     guess = int(guess)
#     if guess == magic_number:
#         print("Thats it ")