# A dictionary stores data as key: value pairs
# This is how one real transaction will look in your tracker
transaction = {
    "name": "Salary",          # key: "name",     value: "Salary"
    "amount": 5000.00,         # key: "amount",   value: 5000.00
    "category": "Income",      # key: "category", value: "Income"
    "type": "income"           # key: "type",     value: "income"
}

# Access a value using its key inside square brackets
print(transaction["name"])
print(transaction["amount"])
# Update a value by assigning to its key
transaction["amount"] = 5500.00
print(f"Updated amount: {transaction['amount']}")

# A list of dictionaries — this is the core data structure of your tracker
transactions = [
    {"name": "Salary",    "amount": 5000.00, "type": "income"},
    {"name": "Rent",      "amount": -1500.00, "type": "expense"},
    {"name": "Groceries", "amount": -200.00,  "type": "expense"}
]

# Loop through the list and access each dictionary's fields
for t in transactions:
    # t is a dictionary on each iteration
    print(f"{t['name']}: ${t['amount']}")

# YOUR TASK: Add two more transactions to the list and print the total amount
transactions.append({"name": "Freelance Work", "amount": 1000.00, "type": "income"})
transactions.append({"name": "Utilities", "amount": -300.00, "type": "expense"})
print(f"Total amount: ${sum(t['amount'] for t in transactions)}")