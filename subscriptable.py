class Table:

    def __init__(self, dict_table):
        self.dict_table = dict_table

    def __getitem__(self, col_header):
        return self.dict_table[col_header]


# ---

table = Table({
    "name": ["Tom", "Dick", "Harry"],
    "age": [40, 21, 33]
})

print(table["age"])