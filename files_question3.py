# snippet 1
file = open("some_file.txt")
lines = file.readlines()
file.close()
for line in lines:
    print(line)

# snippet 2
file = open("some_file.txt")
for line in file:
    print(line)
file.close()