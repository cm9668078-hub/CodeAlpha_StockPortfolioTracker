"""
CodeAlpha Python Internship - Task 2: Stock Portfolio Tracker
Concepts used: dictionary, input/output, basic arithmetic, file handling
"""

# Hardcoded stock prices (per share)
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 370,
    "AMZN": 150,
}


def main():
    portfolio = {}  # stock name -> quantity

    print("=== STOCK PORTFOLIO TRACKER ===")
    print("Available stocks and prices:")
    for name, price in STOCK_PRICES.items():
        print(f"  {name}: ${price}")

    # Take stock names and quantities from the user
    while True:
        name = input("\nEnter stock name (or type 'done' to finish): ").strip().upper()

        if name == "DONE":
            break

        if name not in STOCK_PRICES:
            print("Stock not found. Please choose from the list above.")
            continue

        qty_text = input(f"Enter quantity of {name}: ").strip()
        if not qty_text.isdigit() or int(qty_text) <= 0:
            print("Please enter a valid whole number greater than 0.")
            continue

        qty = int(qty_text)
        # If the same stock is entered twice, add to the old quantity
        portfolio[name] = portfolio.get(name, 0) + qty
        print(f"Added {qty} share(s) of {name}.")

    if not portfolio:
        print("\nNo stocks entered. Goodbye!")
        return

    # Calculate and display the total investment
    total = 0
    report_lines = ["=== PORTFOLIO SUMMARY ==="]
    for name, qty in portfolio.items():
        value = STOCK_PRICES[name] * qty
        total += value
        report_lines.append(f"{name}: {qty} x ${STOCK_PRICES[name]} = ${value}")
    report_lines.append(f"TOTAL INVESTMENT: ${total}")

    print()
    for line in report_lines:
        print(line)

    # Optionally save the result to a file
    save = input("\nSave this result to a file? (y/n): ").strip().lower()
    if save == "y":
        with open("portfolio.txt", "w") as file:
            file.write("\n".join(report_lines))
        print("Saved to portfolio.txt")


if __name__ == "__main__":
    main()