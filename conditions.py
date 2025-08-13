temp = input("Enter the temperature: ")
temp = int(temp)

# AT MOST one block will be executed
# python expects that what follows if and elif is a boolean expression
# if it's not python will convert it to boolean
# the colon indicates the beginning of a code block
if temp < 10:
    # statements in a block must be inden10ted
    # the block ends when the indenting ends
    print("It's cold")
elif temp < 20:
    print("It's mild")
else:
    print("It's hot")

# ---

day = input("Entere the day of the week: ")
day = int(day)

# match is like if but can only be used to tes for equality
# the default case is handled by the underscore
match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    # ...
    case _:
        print("Invalid day")

# ---
# no ternary operator
# assign one or the other value depending on some boolean expression
clothing = "t-shirt" if temp > 15 else "jumper"
