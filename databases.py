# there are many database vendors and many 3rd party libs for talking to them
# the DB API is an attempt to formalise the set of functions we use
# some 3rd party libs implement the DB API, some don't
# there are much more sophisticated tools for talking to DBs incl. ORM (object relational mapping) frameworks e.g. SQLAlchemy

# SQLite is an embedded database
# it is only used for development and testing
# it implements the DB API
import sqlite3

# BASIC STEPS:
# 1. get a connection
# 2. obtain a cursor from the connection
# 3. execute some SQL 
# 4. optionally commit the transaction
# 5. optionally fetch the results from the cursor
# 6. close the connection

# if talking to a real DB you would pass in host, port, password, DB name as minimum
connection = sqlite3.connect("courses.db")

cursor = connection.cursor()

create_table_sql = """
create table if not exists courses (
    id integer primary key,
    name text,
    duration integer,
    trainer text
)
"""

cursor.execute(create_table_sql)

# after successfully running the DB for the first time we can comment this out. 
# Otherwise it will add the data again when being started again leading to duplicates

# insert_sql = "insert into courses (name, duration, trainer) values (?, ?, ?)"

# courses = [
#     ("Python", 5, "Stuart"),
#     ("SQL", 3, "Brian"),
#     ("Linux", 5, "John"),
# ]

# call execute with a tuple to insert one row only
# a transaction is started automatically when you first call execute

# after successfully running the DB for the first time we can comment this out. 
# Otherwise it will add the data again when being started again leading to duplicates

# try:
#     cursor.executemany(insert_sql, courses)
# except:
#     connection.rollback()
# else:
#     connection.commit()

# select_sql = "select * from courses"
# select_sql = "select * from courses where trainer = John" # dont do this
# like is for partial matching
# select_sql = "select * from courses where trainer like ?"    # do this
select_sql = "select * from courses where lower(trainer) like lower (?)"    # adding case insensitivity

# trainer = "John"

trainer = "%jo%" # this is to allow "like" to work

# no return value; results in the cursor
# cursor.execute(select_sql)
cursor.execute(select_sql, (trainer,))

for row in cursor.fetchall():
    print(row)

connection.close()
