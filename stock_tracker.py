import csv

# 1. Hardcoded dictionary for stock prices
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "NVDA": 400,
    "MSFT": 350,
    "AMZN": 130
}

def calculate_portfolio():
    print("--- 📈 Welcome to the Stock Portfolio Tracker 📉 ---")
    print("Available stocks and their prices:")
    for stock, price in STOCK_PRICES.items():
        print(f" - {stock}: ${price}")
    print("-" * 50)

    portfolio = {}
    total_value = 0

    # 2. User Input Loop
    while True:
        ticker = input("\nEnter stock ticker symbol (or type 'done' to finish): ").upper().strip()
        if ticker == 'DONE':
            break
        
        if ticker not in STOCK_PRICES:
            print(f"❌ Sorry, we don't have the price for '{ticker}'. Please choose from the available list.")
            continue
            
        try:
            quantity = int(input(f"Enter the quantity for {ticker}: "))
            if quantity < 0:
                print("❌ Quantity cannot be negative.")
                continue
        except ValueError:
            print("❌ Invalid input. Please enter a whole number for quantity.")
            continue

        # Update portfolio (add up quantities if they enter the same stock twice)
        portfolio[ticker] = portfolio.get(ticker, 0) + quantity

    if not portfolio:
        print("\nYour portfolio is empty. Exiting tracker.")
        return

    # 3. Display Results & Basic Arithmetic
    print("\n" + "="*15 + " PORTFOLIO SUMMARY " + "="*15)
    print(f"{'Stock':<10}{'Quantity':<10}{'Price':<10}{'Total Value':<10}")
    print("-" * 45)

    for ticker, qty in portfolio.items():
        price = STOCK_PRICES[ticker]
        stock_value = qty * price
        total_value += stock_value
        print(f"{ticker:<10}{qty:<10}${price:<9}${stock_value:<10}")

    print("-" * 45)
    print(f"TOTAL INVESTMENT VALUE: ${total_value:,}")
    print("=" * 49)

    # 4. Optional File Handling (Save to CSV)
    save_choice = input("\nWould you like to save this report to a CSV file? (y/n): ").lower().strip()
    if save_choice == 'y':
        filename = "portfolio_summary.csv"
        try:
            with open(filename, mode='w', newline='') as file:
                writer = csv.writer(file)
                # Write header
                writer.writerow(["Stock", "Quantity", "Price Per Unit", "Total Value"])
                # Write data rows
                for ticker, qty in portfolio.items():
                    writer.writerow([ticker, qty, STOCK_PRICES[ticker], qty * STOCK_PRICES[ticker]])
                # Write total row
                writer.writerow([])
                writer.writerow(["TOTAL VALUE", "", "", f"${total_value}"])
            print(f"✅ Success! Portfolio saved to '{filename}'.")
        except IOError:
            print("❌ Error: Could not save the file.")

if __name__ == "__main__":
    calculate_portfolio()
