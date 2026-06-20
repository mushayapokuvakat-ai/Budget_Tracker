# Save data so it survives after the program closes
# ============================================================

# import gives you access to Python's built-in libraries
# json lets you save and load Python dictionaries as text files
import json

transactions = [
    {"name": "Salary",    "amount": 5000.00, "type": "income"},
    {"name": "Rent",      "amount": -1500.00, "type": "expense"},
    {"name": "Groceries", "amount": -200.00,  "type": "expense"}
]

# open() opens a file
# "w" means write mode — creates the file if it doesn't exist, overwrites if it does
# as f means we refer to the file as "f" inside this block
with open("transactions.json", "w") as f:
    # json.dump() converts the Python list into JSON text and writes it to the file
    # indent=2 makes the file human-readable with 2-space indentation
    json.dump(transactions, f, indent=2)

print("Transactions saved to transactions.json")

# YOUR TASK: Open transactions.json in VS Code and confirm the data looks correct
