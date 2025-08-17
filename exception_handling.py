# exception: an error
# two broad categories:
# 1. those that occur because of bad code; should NOT be subject to exception handling
# 2. those that occur because of some environmental/user problem; should be subject to exception handling
# an exception/error object is created and passed to the calling function
# if object winds up with the interpreted it will stop executing and write the error object to stdout

# DON'T wrap this code in a try block, just fix it
# nums = [1, 2, 3]
# print(nums[3])

# ---

while True:
    num = input("Enter a number: ")
    try:
        # an error may occur in this block
        num = float(num)
    except ValueError as error:
        # this block is executed IF there is an error raised in the try block
        print("That's not a number.")
        print(error)
    else:
        # this block is executed if no error is raised
        print("The number squared is", num ** 2)
        break
    finally:
        # this block is executed regardless of whether an error is raised
        # close resources in here if necessary
        pass