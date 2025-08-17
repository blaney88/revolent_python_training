# num = int(input("Enter a number: "))
# square = num ** 2
# print("The square of", num, "is", square)

while True:
    num = input("Enter a number: ")
    try:
        num = int(num)
        break
    except:
        print("That's not a valid number - try again")

square = num ** 2
print("The square of", num, "is", square)