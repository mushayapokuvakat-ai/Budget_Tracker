# Load saved data back into your program
# ============================================================

import json

# "r" means read mode — opens existing file for reading only
with open("transactions.json", "r") as f:
    # json.load() reads the JSON text from the file
    # and converts it back into a Python list of dictionaries
    transactions = json.load(f)

# Now transactions is a normal Python list again
print(f"Loaded {len(transactions)} transactions")

# Loop through and display each one
for t in transactions:
    print(f"{t['name']}: ${t['amount']} ({t['type']})")
# YOUR TASK: Calculate and print the net balance from the loaded transactions
net_balance = sum(t['amount'] for t in transactions)
print(f"Net balance: ${net_balance}")