# Build the first working version of the Budget CLI Tracker
# ============================================================

import json

# The file where all transactions will be saved
DATA_FILE = "transactions.json"

def load_transactions():
    # Try to load existing transactions from the JSON file
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        # If the file doesn't exist yet, start with an empty list
        return []
def save_transactions(transactions):
    # Write the current list of transactions to the JSON file
    with open(DATA_FILE, "w") as f:
        json.dump(transactions, f, indent=2)

def add_transaction(transactions):
    # Collect input from the user
    name = input("Transaction name: ")

    # Keep asking until we get a valid number
    while True:
        try:
            amount = float(input("Amount (positive = income, negative = expense): "))
            break
        except ValueError:
            print("Please enter a valid number.")

    category = input("Category: ")

    # Build the transaction dictionary
    transaction = {
        "name": name,
        "amount": amount,
        "category": category,
        "type": "income" if amount > 0 else "expense"
    }
      # Add to the list and save immediately
    transactions.append(transaction)
    save_transactions(transactions)
    print(f"Saved: {name}")

def show_summary(transactions):
    # Calculate totals using a loop
    total_income = 0
    total_expenses = 0

    for t in transactions:
        if t["type"] == "income":
            total_income += t["amount"]   # += adds to the existing value
        else:
            total_expenses += t["amount"] # expenses are negative numbers
     # Net balance = income + expenses (expenses are already negative)
    net = total_income + total_expenses

    print(f"\n--- Summary ---")
    print(f"Income:   ${total_income:.2f}")   # :.2f formats to 2 decimal places
    print(f"Expenses: ${total_expenses:.2f}")
    print(f"Balance:  ${net:.2f}")
    print(f"---------------\n")
def main():
    # Load existing data when program starts
    transactions = load_transactions()

    # Main program loop — keeps running until user quits
    while True:
        print("\n1. Add transaction")
        print("2. View summary")
        print("3. Quit")

        choice = input("Choose: ")

        if choice == "1":
            add_transaction(transactions)
        elif choice == "2":
            show_summary(transactions)
        elif choice == "3":
            # Break exits the while loop, ending the program
            print("Goodbye.")
            break
        else:
            print("Invalid choice. Enter 1, 2 or 3.")

# This line means: only run main() if this file is executed directly
# Not if it's imported by another file
if __name__ == "__main__":
    main()
