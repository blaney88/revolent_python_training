# Python memory is divided into two main parts
# 1. stack: functions in execution and their local variables
# 2. heap: objects

def f1():
    print("f1")
    # this error will be pushed down the stack to f2( since f2 is calling f1)
    raise Exception()

def f2():
    print("f2")
    f1()

def f3():
    print("f3")
    try:
        f2()
    except:
        print("An error ocurred in f2")

if __name__ == "__main__":
    # the stack:
    # f1()
    # f2()
    # f3()
    f3()