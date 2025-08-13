# string: an immutable indexed container of characters

# double or single quotes
greeting = "Hello"
greeting = 'Hello'

# escape character - \
quote = "He said \"to be or not to be\""    # how to use quotes within quotes
path = "C:\\Documents\\reports"
lines = "Line 1\nLine2\nLine3\n"            # new line

# triple quote strings - new line characters are interpreted literally
sql = """
select * from movies n
where n.genre = 'Comedy'
groupby n.rating
"""

# concatenation
name = "Fred"
email = "fed@gmail.com"
sentence = name + "'s email is " + email    # dont do this
sentence = f"{name}'s email is {email}"     # do this

# formatting
accounts = [
    {"name": "Smith", "number": 1234, "balance": 100},
    {"name": "Jones", "number": 2345, "balance": 200},
    {"name": "Wilson", "number": 3456, "balance": 1000}
]
for account in accounts:
    print(f"{account["name"]:20}{account["number"]:5}{account["balance"]:10}")

# iterating
for char in greeting:
    print(char)

