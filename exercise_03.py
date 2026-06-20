amount = float(input("Enter an amount (positive = income, negative = expense): "))

# if / elif / else lets your program take different paths
if amount > 0:
    # This block runs when amount is greater than zero
    print("This is an income entry")
elif amount < 0:
    # This block runs when amount is less than zero
    print("This is an expense entry")
else:
    # This block runs when amount is exactly zero
    print("Amount is zero — nothing to record")

# YOUR TASK: Add a check — if the amount is over 10000, print a warning
if amount > 10000:
    print("Warning: This is a large transaction!")