 # -------------------------------
# Stock Portfolio Tracker
# -------------------------------

# Hardcoded stock prices
stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 310,
    "GOOG": 150,
    "AMZN": 140
}

portfolio = []
total_investment = 0

print("=" * 45)
print("      STOCK PORTFOLIO TRACKER")
print("=" * 45)

print("\nAvailable Stocks:")
for stock, price in stocks.items():
    print(f"{stock} : ₹{price}")

while True:

    stock_name = input("\nEnter Stock Name: ").upper()

    if stock_name not in stocks:
        print("Stock not available!")
        continue

    try:
        quantity = int(input("Enter Quantity: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    investment = stocks[stock_name] * quantity

    portfolio.append((stock_name, quantity, investment))

    total_investment += investment

    choice = input("Add another stock? (y/n): ").lower()

    if choice != 'y':
        break

print("\n" + "=" * 45)
print("Portfolio Summary")
print("=" * 45)

for stock, qty, value in portfolio:
    print(f"{stock} x {qty} = ₹{value}")

print("-" * 45)
print(f"Total Investment = ₹{total_investment}")

# Save into text file
with open("portfolio.txt", "w") as file:

    file.write("STOCK PORTFOLIO\n")
    file.write("=" * 35 + "\n")

    for stock, qty, value in portfolio:
        file.write(f"{stock} x {qty} = ₹{value}\n")

    file.write("-" * 35 + "\n")
    file.write(f"Total Investment = ₹{total_investment}")

print("\nPortfolio saved successfully in portfolio.txt")