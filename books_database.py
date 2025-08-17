# import sqlite3

# connection = sqlite3.connect("books.sqlite.db")

# cursor = connection.cursor()

# select_sql = "select * from books where lower(title) like lower (?)"
# while True:
#     user_input = input("Enter title to search or q to quit: ")
#     if user_input.lower() == "q":
#         print("Goodbye")
#         connection.close()
#         break
#     partial_title = user_input
#     cursor.execute(select_sql, [f"%{partial_title}%"])
#     rows = cursor.fetchall()
#     if rows:
#         for row in rows:
#             Id, title, author, category = row
#             print(f"{Id:<5} {title:40} {author:25} {category}")
#     else:
#         print("No matching books!")

import book_functions as bf

while True:
    user_input = input("Enter title to search or q to quit: ")
    if user_input.lower() == "q":
        print("Goodbye")
        break
    partial_title = user_input
    books = bf.get_books_by_title(partial_title)
    bf.print_books_to_stdout(books)