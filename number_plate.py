# import re

# def valid_number_plate(string):
#     pattern = "^[A-Z]{2}]\d{2} [A-Z]{3}$"
#     return bool(re.match(pattern, string))

def is_valid_number_plate(string):
    import re
    pattern = r"^[A-Z]{2}\d{2} [A-Z]{3}$"
    return bool(re.match(pattern, string))