# scope: the visibility and durability of a variable

# global variables are visible to all functions and live for as long as the script is executing
my_global = "My global"

def my_function():
    # to write to a global variable I must use the global keyword
    # this will work even if the global variable has not yet been declared!
    global my_global

    # local variables are visible to the function in which it is declared and lives for as long as the function is executing
    my_local = "My local"

    # despite having the same name as a global this is a local variable
    # if you assign to a variable in a function it is assumed to be local!
    # if you read a variable only it is assumed to be global
    my_global = "My modified global"
    print(my_local)
    print(my_global)

def another_function():
    my_local = "Another local"

my_function()
print(my_global)