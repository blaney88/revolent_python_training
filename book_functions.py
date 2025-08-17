def get_books_by_title(partial_title):
    # TODO handle the unhappy path
    import sqlite3
    with sqlite3.connect("books.sqlite.db") as conn:
        cursor = conn.cursor()
        sql = "select * from books where lower(title) like lower(?)"
        cursor.execute(sql, [f"%{partial_title}%"])
        return cursor.fetchall()

def print_books_to_stdout(books: list[tuple]):
    if books:
        for book in books:
            Id, title, author, category = book
            print(f"{Id:<5} {title:40} {author:25} {category}")
    else:
        print("No matching books!")