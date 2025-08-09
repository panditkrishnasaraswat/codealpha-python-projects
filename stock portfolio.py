# Task 2: Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,   # Apple
    "TSLA": 250,   # Tesla
    "GOOGL": 140,  # Alphabet
    "AMZN": 135,   # Amazon
    "MSFT": 320    # Microsoft
}

print("Welcome to the Stock Portfolio Tracker!")
print("Available stocks and prices:")
for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

# Input number of different stocks user owns
num_stocks = int(input("\nHow many different stocks do you own? "))

portfolio = {}
total_investment = 0

for _ in range(num_stocks):
    stock_name = input("Enter stock symbol (e.g., AAPL): ").upper()

    if stock_name not in stock_prices:
        print("Stock not found in price list. Please try again.")
        continue

    quantity = int(input(f"Enter quantity of {stock_name}: "))

    investment = stock_prices[stock_name] * quantity
    portfolio[stock_name] = {
        "quantity": quantity,
        "investment": investment
    }
    total_investment += investment

# Display portfolio summary
print("\n--- Portfolio Summary ---")
for stock, data in portfolio.items():
    print(f"{stock} - Quantity: {data['quantity']}, "
          f"Investment: ${data['investment']}")

print(f"\nTotal Investment Value: ${total_investment}")
