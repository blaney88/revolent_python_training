year = input("Enter which year you were born: ")
year = int(year)

if year < 1946:
    print("Maturist")
elif year < 1961:
    print("Baby Boomer")
elif year < 1981:
    print("Gen X")
elif year < 1996:
    print("Millenial")
else:
    print("Gen Z")