# the builtin open function is used to read and write files

quiz2_file = open("quiz_2.txt")

# what the open function returns depends on the args you pass it
# if you open a text file you will get back a TextIOWrapper
print(type(quiz2_file))

# readlines returns a list of str
lines = quiz2_file.readlines()

# we MUST close the file to ensure no leaked resources
quiz2_file.close()

for line in lines:
    # print function adds newline char by default
    print(line.strip())

# ---

# for very large files you should NOT call readlines
# it will try to read the entire contents into memory and will likely result in an out of memory exception
# the object returned by the open function is  iterable and will make use of buffering

quiz2_file = open("quiz_2.txt")

# lines = []

# reading like this will take advantage of buffering
# you will be able to read files of ANY size without runing out of memory
for line in quiz2_file:
    # we must do all we need to do with line in the for loop
    print(line.strip())
    # lines.append(line)

quiz2_file.close()

# ---

# the default mode is r for read
# to write to a file we set the mode to w (write and truncate) or a (append)
# in boith cases the file will be created if it doesnt exist

cities_file = open("cities.txt", mode="a")

cities_file.write("Southampton\n")
cities_file.write("Manchester\n")
cities_file.write("Glasgow\n")

cities_file.close()

# ---

# a context manager is an object where class implements __enter__ and __exit__
# file readers and DB connections are context managers
# the __exit__ is used to close the file/connection
# when used in a width block the __enter__ method is called at the start and the __exit__ method at the end

with open("quiz_1.txt") as quiz1_file:
    for line in quiz1_file:
        print(line.strip())