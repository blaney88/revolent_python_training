# def my_function():
#     raise Exception()

# try:
#     total = 1
#     my_function() # calls exception so skips right into except
#     total += 1    # this gets skipped because the function calls the exception 
# except:
#     total += 1
# finally:
#     total += 1

# print(total)

#  total = 3

total = 0

def f1():
    global total
    total += 1

def f2():
    global total
    total += 2
    raise Exception()
    f1()

def f3():
    global total
    total += 3
    f2()

try:
    f3()
    total += 5
except:
    total -= 1

print(total)

# total = 4