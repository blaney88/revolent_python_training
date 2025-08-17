# TODO
# code a script/app that enables the user to search Netflix titles
# the user should be able to search by title at least
# expect a command line script/app
# think about readability, maintainability and testability

# file = open("netflix_titles.csv")
# lines = file.readlines()

# for line in lines:
#     columns = lines.split(",")

# open the file

# file = open("netflix_titles.csv")
# lines = file.readlines()
# file.close()

# search for a title

TITLE_INDEX = 2
TYPE_INDEX = 1

while True:
    print("1) Search by title")
    print("2) Search by type (Movie/TV Show)")
    print("q) Quit")
    user_choice = input("Select an option: ").lower()

    if user_choice == "q":
        print("Goodbye")
        break

    results = []

    if user_choice == "1":
        search = input("Enter movie title: ").lower()
        if search == "":
            print("Please enter a title.")
            continue

        file = open("netflix_titles.csv")
        for line in file:
            columns = line.strip().split(",")
            if len(columns) > TITLE_INDEX:
                title = columns[TITLE_INDEX]
                if search in title.lower():
                    results.append(columns)
        file.close()

    elif user_choice == "2":
        search = input("Enter Type (Movie/TV Show): ").lower()
        if search == "":
            print("Please enter Movie or TV Show.")
            continue

        file = open("netflix_titles.csv")
        for line in file:
            columns = line.strip().split(",")
            if len(columns) > TYPE_INDEX:
                item_type = columns[TYPE_INDEX].lower()
                if search in item_type: 
                    results.append(columns)
        file.close()

    else:
        print("Please choose 1, 2, or q.")
        continue

    if len(results) == 0:
        print("No results found.")
    else:
        print(f"\nFound {len(results)} result(s). Showing first 20:\n")
        count = 0
        for cols in results:
            title = cols[TITLE_INDEX] if len(cols) > TITLE_INDEX else ""
            item_type = cols[TYPE_INDEX] if len(cols) > TYPE_INDEX else ""
            print(f"- {title} | {item_type}")
            count += 1
            if count >= 20:
                break
