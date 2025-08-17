# 1234 Credit:
# David Smith,500.0
# 2345 Debit:
# Sarah Jones,-150.0

# import re

def parse_accounts(data: str):
    import re
    pattern = r"(\d{4})\s(Credit|Debit):\s[A-z]+\s([A-z]+),([-\d\.]+)"
    results = re.findall(pattern, data)
    # print(results)
    accounts = []
    for number, _, last_name, balance in results:
        accounts.append({
            "number": int(number),
            "last_name": last_name,
            "balance": float(balance)
        })
    return accounts

    # ---

data = """1234 Credit:
David Smith,500.0
2345 Debit:
Sarah Jones,-150.0"""
print(parse_accounts(data))