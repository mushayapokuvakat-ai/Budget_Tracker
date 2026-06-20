# Reusable blocks of logic with inputs and outputs
# ============================================================

# def defines a function
# The words in brackets are parameters — inputs the function expects
def add_transaction(name, amount, category):
    # This function builds and returns a transaction dictionary
    # return sends a value back to whoever called the function
    transaction = {
        "name": name,
        "amount": amount,
        "category": category,
        # Determine type automatically based on whether amount is positive
        "type": "income" if amount > 0 else "expense"
    }
    return transaction
# Call the function and store the result in a variable
t1 = add_transaction("Salary", 5000, "Work")
t2 = add_transaction("Rent", -1500, "Housing")

print(t1)
print(t2)

# YOUR TASK: Write a function called get_summary(transactions)
# It takes a list of transactions and prints total income, total expenses, net balance
def get_summary(transactions):
    total_income = sum(t['amount'] for t in transactions if t['type'] == 'income')
    total_expenses = sum(t['amount'] for t in transactions if t['type'] == 'expense')
    net_balance = total_income + total_expenses  # expenses are negative

    print(f"Total Income: ${total_income}")
    print(f"Total Expenses: ${total_expenses}")
    print(f"Net Balance: ${net_balance}")
