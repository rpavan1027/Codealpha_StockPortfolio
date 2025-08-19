stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 130,
    "MSFT": 220
}
def main():
    portfolio = {}
    print("\n Welcome to Stock Portfolio Tracker!")
    print("Available Stocks:", ', '.join(stock_prices.keys()))
    print("Type 'done' anytime to stop\n")
    while True:
        symbol = input("Enter stock symbol: ").strip().upper()
        if symbol == "DONE":
            break

        if symbol not in stock_prices:
            print("Stock not available. Please try again.\n")
            continue

        try:
            qty_input = input(f"Enter quantity for {symbol}: ").strip()
            qty = int(qty_input)
            if qty <= 0:
                print("Quantity must be a positive number.\n")
                continue
            portfolio[symbol] = portfolio.get(symbol, 0) + qty
        except ValueError:
            print("Please enter a **valid number** for quantity.\n")
            continue

    if not portfolio:
        print("No valid stocks were added.")
        return
    print("\n Investment Summary:")
    total = 0
    for stock, qty in portfolio.items():
        price = stock_prices[stock]
        amount = price * qty
        total += amount
        print(f"{stock}: {qty} shares × ₹{price} = ₹{amount}")

    print(f"\n Total Investment: ₹{total}")
    save = input("\nDo you want to save this summary to a file? (y/n): ").lower()
    if save == 'y':
        try:
            with open("portfolio.txt", "w") as file:
                for stock, qty in portfolio.items():
                    price = stock_prices[stock]
                    amount = price * qty
                    file.write(f"{stock}: {qty} × ₹{price} = ₹{amount}\n")
                file.write(f"\nTotal Investment: ₹{total}\n")
            print(" Saved to 'portfolio.txt'")
        except Exception as e:
            print(" Error saving file:", e)
main()
