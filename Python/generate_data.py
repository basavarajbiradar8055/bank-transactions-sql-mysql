import random
from datetime import date, timedelta

random.seed(42)

# ── Reference Lists ──────────────────────────────────────────────────────────
first_names = ["Raj", "Priya", "Amit", "Sneha", "Vikram", "Anita", "Suresh", "Kavya",
               "Arjun", "Divya", "Rohit", "Pooja", "Karthik", "Meera", "Sanjay", "Neha",
               "Manoj", "Swati", "Deepak", "Ritu"]
last_names  = ["Sharma", "Patel", "Reddy", "Kumar", "Singh", "Rao", "Gupta", "Nair",
               "Iyer", "Joshi", "Mehta", "Verma", "Pillai", "Naidu", "Desai"]

cities_states = [
    ("Bengaluru", "Karnataka"), ("Mumbai", "Maharashtra"), ("Delhi", "Delhi"),
    ("Hyderabad", "Telangana"), ("Chennai", "Tamil Nadu"), ("Pune", "Maharashtra"),
    ("Kolkata", "West Bengal"), ("Ahmedabad", "Gujarat")
]

branches = [
    ("MG Road Branch",   "Bengaluru", "Karnataka"),
    ("Andheri Branch",   "Mumbai",    "Maharashtra"),
    ("Connaught Branch", "Delhi",     "Delhi"),
    ("Banjara Hills Branch", "Hyderabad", "Telangana"),
    ("T Nagar Branch",   "Chennai",   "Tamil Nadu"),
    ("Koregaon Branch",  "Pune",      "Maharashtra"),
    ("Salt Lake Branch", "Kolkata",   "West Bengal"),
    ("Navrangpura Branch","Ahmedabad","Gujarat"),
]

account_types = ["Savings", "Current"]
txn_types     = ["Deposit", "Withdrawal", "Transfer"]


def random_date(start, end):
    delta = (end - start).days
    return start + timedelta(days=random.randint(0, delta))


# ── Generate SQL File ────────────────────────────────────────────────────────
with open("../SQL/02_data.sql", "w", encoding="utf-8") as f:
    f.write("USE bank_transactions;\n\n")

    # Branches
    f.write("-- ── Insert Branches ──\n")
    f.write("INSERT INTO branches (branch_name, city, state) VALUES\n")
    rows = [f"('{b[0]}', '{b[1]}', '{b[2]}')" for b in branches]
    f.write(",\n".join(rows) + ";\n\n")

    # Customers (300)
    f.write("-- ── Insert Customers ──\n")
    f.write("INSERT INTO customers (full_name, gender, dob, city, state, join_date) VALUES\n")
    customer_rows = []
    for i in range(300):
        name = f"{random.choice(first_names)} {random.choice(last_names)}"
        gender = random.choice(["Male", "Female"])
        dob = random_date(date(1965, 1, 1), date(2002, 12, 31))
        city, state = random.choice(cities_states)
        join_date = random_date(date(2018, 1, 1), date(2024, 12, 31))
        customer_rows.append(f"('{name}', '{gender}', '{dob}', '{city}', '{state}', '{join_date}')")
    f.write(",\n".join(customer_rows) + ";\n\n")

    # Accounts (350) - some customers have 2 accounts
    f.write("-- ── Insert Accounts ──\n")
    f.write("INSERT INTO accounts (customer_id, branch_id, account_type, balance, open_date, status) VALUES\n")
    account_rows = []
    for i in range(350):
        customer_id = random.randint(1, 300)
        branch_id   = random.randint(1, 8)
        acc_type    = random.choice(account_types)
        balance     = round(random.uniform(500, 500000), 2)
        open_date   = random_date(date(2018, 1, 1), date(2024, 12, 31))
        status      = random.choices(["Active", "Inactive"], weights=[90, 10])[0]
        account_rows.append(f"({customer_id}, {branch_id}, '{acc_type}', {balance}, '{open_date}', '{status}')")
    f.write(",\n".join(account_rows) + ";\n\n")

    # Transactions (6000) across 2023-2024
    f.write("-- ── Insert Transactions ──\n")
    f.write("INSERT INTO transactions (account_id, transaction_date, transaction_type, amount, balance_after) VALUES\n")
    txn_rows = []
    balance_tracker = {i: round(random.uniform(5000, 100000), 2) for i in range(1, 351)}

    for i in range(6000):
        account_id = random.randint(1, 350)
        txn_date   = random_date(date(2023, 1, 1), date(2024, 12, 31))
        txn_type   = random.choices(txn_types, weights=[40, 35, 25])[0]
        amount     = round(random.uniform(100, 50000), 2)

        if txn_type == "Deposit":
            balance_tracker[account_id] += amount
        else:
            balance_tracker[account_id] = max(0, balance_tracker[account_id] - amount)

        balance_after = round(balance_tracker[account_id], 2)
        txn_rows.append(f"({account_id}, '{txn_date}', '{txn_type}', {amount}, {balance_after})")

    # Write in chunks of 500 to avoid one giant line
    for chunk_start in range(0, len(txn_rows), 500):
        chunk = txn_rows[chunk_start: chunk_start + 500]
        f.write(",\n".join(chunk))
        f.write(";\n")
        if chunk_start + 500 < len(txn_rows):
            f.write("INSERT INTO transactions (account_id, transaction_date, transaction_type, amount, balance_after) VALUES\n")

print("Generated SQL/02_data.sql")
print("Branches: 8 | Customers: 300 | Accounts: 350 | Transactions: 6000")
