
# CodeAlpha Internship - Task 2
# Project: Stock Portfolio Tracker

import csv

# 1. Available stock prices (manually defined)
stock_prices = {
    "AAPL": 180.0,
    "TSLA": 250.0,
    "MSFT": 420.0,
    "GOOGL": 175.0,
    "AMZN": 190.0
}

# 2. Store portfolio details
portfolio = {}


# 3. Display available stocks
def display_available_stocks():
    print("\n========== AVAILABLE STOCKS ==========")

    for stock, price in stock_prices.items():
        print(f"{stock}: ${price:.2f}")

    print("======================================")


# 4. Add stock to portfolio
def add_stock():
    display_available_stocks()

    stock = input("\nEnter stock symbol: ").strip().upper()

    if stock not in stock_prices:
        print("Invalid stock symbol!")
        return

    try:
        quantity = int(input("Enter quantity: "))
        purchase_price = float(
            input("Enter purchase price per share: $")
        )

        if quantity <= 0 or purchase_price <= 0:
            print("Quantity and price must be greater than zero.")
            return

        if stock in portfolio:
            old_quantity = portfolio[stock]["quantity"]
            old_price = portfolio[stock]["purchase_price"]

            new_quantity = old_quantity + quantity

            average_price = (
                (old_quantity * old_price) +
                (quantity * purchase_price)
            ) / new_quantity

            portfolio[stock]["quantity"] = new_quantity
            portfolio[stock]["purchase_price"] = average_price

        else:
            portfolio[stock] = {
                "quantity": quantity,
                "purchase_price": purchase_price
            }

        print(f"\nSuccessfully added {quantity} shares of {stock}!")
        print(f"Purchase Price: ${purchase_price:.2f}")

    except ValueError:
        print("Please enter valid numeric values.")


# 5. View portfolio and calculate profit/loss
def view_portfolio():
    print("\n========== MY STOCK PORTFOLIO ==========")

    if not portfolio:
        print("Your portfolio is empty.")
        return

    total_investment = 0
    total_current_value = 0

    print(
        f"{'STOCK':<10}{'QTY':<8}"
        f"{'BUY PRICE':<14}{'CURRENT':<12}{'P/L':<12}"
    )
    print("-" * 56)

    for stock, details in portfolio.items():
        quantity = details["quantity"]
        purchase_price = details["purchase_price"]
        current_price = stock_prices[stock]

        investment = quantity * purchase_price
        current_value = quantity * current_price
        profit_loss = current_value - investment

        total_investment += investment
        total_current_value += current_value

        print(
            f"{stock:<10}{quantity:<8}"
            f"${purchase_price:<13.2f}"
            f"${current_price:<11.2f}"
            f"${profit_loss:<11.2f}"
        )

    total_profit_loss = total_current_value - total_investment

    print("-" * 56)
    print(f"Total Investment: ${total_investment:.2f}")
    print(f"Current Value: ${total_current_value:.2f}")
    print(f"Total Profit/Loss: ${total_profit_loss:.2f}")

    if total_profit_loss > 0:
        print("Status: You are in PROFIT!")
    elif total_profit_loss < 0:
        print("Status: You are in LOSS.")
    else:
        print("Status: No Profit, No Loss.")


# 6. Export portfolio to CSV
def export_portfolio():
    if not portfolio:
        print("\nYour portfolio is empty. Nothing to export.")
        return

    filename = "my_stock_portfolio.csv"

    try:
        with open(filename, mode="w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow([
                "Stock",
                "Quantity",
                "Purchase Price",
                "Current Price",
                "Investment",
                "Current Value",
                "Profit/Loss"
            ])

            for stock, details in portfolio.items():
                quantity = details["quantity"]
                purchase_price = details["purchase_price"]
                current_price = stock_prices[stock]

                investment = quantity * purchase_price
                current_value = quantity * current_price
                profit_loss = current_value - investment

                writer.writerow([
                    stock,
                    quantity,
                    purchase_price,
                    current_price,
                    investment,
                    current_value,
                    profit_loss
                ])

        print(f"\nPortfolio exported successfully to {filename}!")

    except OSError as error:
        print(f"Error exporting portfolio: {error}")



# Main menu
def main():
    while True:
        print("\n**************************************")
        print("       STOCK PORTFOLIO TRACKER")
        print("**************************************")

        print("1. Display Available Stocks")
        print("2. Add Stock to Portfolio")
        print("3. View Portfolio and Profit/Loss")
        print("4. Export Portfolio to CSV")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            display_available_stocks()

        elif choice == "2":
            add_stock()

        elif choice == "3":
            view_portfolio()

        elif choice == "4":
            export_portfolio()

        elif choice == "5":
            print("\nThank you for using Stock Portfolio Tracker!")
            break

        else:
            print("Invalid choice! Please select 1, 2, 3, 4 or 5.")


if __name__ == "__main__":
    main()



# 8. Start the application
if __name__ == "__main__":
    main()

