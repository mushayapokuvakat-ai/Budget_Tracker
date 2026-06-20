# Handle bad input without crashing
# ============================================================

def get_valid_amount():
    # A while loop keeps running until we explicitly break out of it
    while True:
        # try: attempts the code inside
        # except: catches errors so the program doesn't crash
        try:
            amount = float(input("Enter amount: "))
            # If we reach this line, conversion succeeded — exit the loop
            return amount
        except ValueError:
            # ValueError fires when float() receives something it can't convert
            # e.g. the user types "abc" instead of a number
            print("Invalid input. Please enter a number.")
            # The loop continues and asks again
# Call the function — it won't return until it gets a valid number
amount = get_valid_amount()
print(f"Valid amount received: {amount}")

# YOUR TASK: Write a similar function get_valid_category()
# It should only accept: "income", "housing", "food", "transport", "other"
def get_valid_category():
    valid_categories = {"income", "housing", "food", "transport", "other"}
    while True:
        category = input("Enter category (income, housing, food, transport, other): ").lower()
        if category in valid_categories:
            return category
        else:
            print("Invalid category. Please choose from: income, housing, food, transport, other.")