total = 0
while True:
    value = input("Enter a number or q to quit: ")
    if value == "q":
        break
    else:
        value = float(value)
        total += value
        print(total)
