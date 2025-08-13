# args: variable-length parameter
# the args param. must come AFTER required params.

# where the * prefixes a param. n args will be wrapped in a tuple
def mean(*nums):
    # each arguement passed in will be wrapped in a tuple
    return sum(nums) / len(nums)

print(mean(5, 6, 1, 9, 9, 8))

# what if I have a list of numbers I want to pass in?
nums =[5, 6, 1, 9, 9, 8]
# where the * prefixes an arg the container will be unwrapped into n args
print(mean(*nums))

# ---

# kwargs: variable-length keyword parameter
# kwargs must come AFTER args (if present)

def draw_circle(x, y, radious, **options):
    print("Drawing circle with options", options)

# all of the named args wrapped in a dict called options
draw_circle(0, 0, 5, colour="red", filled=True, opacity=0.5)

# what if I have adt of options I want to pass in?
my_options = {'colour': 'red', 'filled': True, 'opacity': 0.5}
draw_circle(0, 0, 5, **my_options)