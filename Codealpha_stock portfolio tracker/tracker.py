# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320,
    "AMZN": 150
}

portfolio = {}
total_value = 0

print("---- STOCK PORTFOLIO TRACKER ----")
print("Available stock prices:", stock_prices)
print("Type 'done' when finished.\n")

# Taking user input
while True:
    stock = input("Enter stock symbol (AAPL/TSLA/MSFT etc): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not found! Try again.\n")
        continue

    quantity = int(input(f"Enter quantity of {stock}: "))

    portfolio[stock] = portfolio.get(stock, 0) + quantity

# Calculate total value
print("\n----- Portfolio Summary -----")
for stock, qty in portfolio.items():
    value = qty * stock_prices[stock]
    total_value += value
    print(f"{stock} - Qty: {qty} | Price: {stock_prices[stock]} | Value: ${value}")

print("------------------------------")
print(f"Total Investment Value: ${total_value}")

# Ask user if they want to save the file
save = input("\nDo you want to save the portfolio? (yes/no): ").lower()

if save == "yes":
    file_type = input("Enter file type (txt/csv): ").lower()

    if file_type == "txt":
        with open("portfolio.txt", "w") as f:
            f.write("Stock Portfolio Summary\n")
            f.write("-----------------------\n")
            for stock, qty in portfolio.items():
                f.write(f"{stock} - Qty: {qty}, Value: {qty * stock_prices[stock]}\n")
            f.write(f"\nTotal Investment Value: {total_value}")
        print("Saved as portfolio.txt")

    elif file_type == "csv":
        with open("portfolio.csv", "w") as f:
            f.write("Stock,Quantity,Price,Value\n")
            for stock, qty in portfolio.items():
                f.write(f"{stock},{qty},{stock_prices[stock]},{qty * stock_prices[stock]}\n")
        print("Saved as portfolio.csv")

    else:
        print("Invalid file type! File not saved.")

print("\nThank you for using the Stock Tracker!")
