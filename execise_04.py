# A list holds multiple items in order, using square brackets
# Each item here is a string — later they will be dictionaries
transactions = ["Salary", "Rent", "Groceries", "Transport"]

# Print the whole list
print(transactions)

# Access a specific item by its index (position)
# Python counts from 0, not 1
print(transactions[0])   # prints "Salary"
print(transactions[2])   # prints "Groceries"

# len() returns the number of items in a list
print(f"Total transactions: {len(transactions)}")
# append() adds a new item to the end of the list
transactions.append("Internet Bill")
print(transactions)

# Loop through every item in the list
# The variable 't' takes the value of each item one by one
for t in transactions:
    print(f"- {t}")

# YOUR TASK: Remove "Transport" from the list using .remove() and print the result
transactions.remove("Transport")
print(transactions)