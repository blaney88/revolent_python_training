# type annotation: a type hintused by third party tools and editor; ignored by the interpreter
# the exists static type checkers for python such as mypy
# mypy will verify your code against you type annotations
# to compile your code with mypy: python3 -m mypy <script>

# radius should be an object of the int class
# float is the return type
# return types can be inferred most of the time
def circumference(radius: int) -> float:
    import math
    return 2 * math.pi * radius

# ---

# print(circumference("five"))

# ---

# you can apply annotations to variables
user: dict[str, str] = {}
user["password"] = 1234

# ---

# unions allow for variability

# width and height may be ints or floats

def rect_perimeter(width: int | float, height: int | float):
    return 2 * (width + height)

# ---

# you can create your own types without coding classes

Number = int | float
StrDict = dict[str, str]