# pattern matching: the matching of a string to a given pattern
# regular expression (regex) is a sequence of characters that define a pattern

# re is a standard lib module; it stands for regular expressions
import re

email = "stuartb@stayahead.com"

# the . means any character except the newline character
#  + is a quantifier meaning one or more of the previous character
#  the @ is not a special character; it is interpreted literally
# pattern = ".+@.+"

# \w is a word character (a-Z, 0-9, _)
# [] is a set (any one of these)
# \. is the literal .
# ^ the beginning of the string
# $ the end of the string
# () is a capturing group
pattern = "^([\w\.]+)@([\w\.]+)$"

# the match function accepts a string and a pattern and returns a Match object
# match will always match from the beginning of the string!
# use the search function to search from the middle of the string
# use the findall function to find ALL the matches in the string
match = re.match(pattern, email)
print(match)

if match:
    print("The email is valid")
else:
    print("The email is invalid")

# we can extract the parts of the string that coincide with the groups
print(match.groups())
print(match.group(1))
print(match.group(2))