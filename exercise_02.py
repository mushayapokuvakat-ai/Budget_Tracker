    
# ============================================================

# input() always returns a string — even if user types a number
name = input("Enter transaction name: ")
category = str(input("Enter transaction category: "))

# So we must convert it to float manually using float()
# If the user types letters here, this will crash — we fix that later
amount = float(input("Enter amount: "))

# Print a summary using an f-string
print(f"Transaction: {name} — ${amount} - Category: {category}")



