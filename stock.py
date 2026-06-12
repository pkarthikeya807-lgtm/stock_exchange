import csv

# 1. Hardcoded stock prices dictionary
STOCK_PRICES = {
    "AAPL": 180.00,
    "TSLA": 250.00,
    "GOOG": 150.00,
    "AMZN": 175.00,
    "MSFT": 420.00
}

def display_available_stocks():
    print("\n--- Available Stocks & Current Prices ---")
    for stock, price in STOCK_PRICES.items():
        print(f"{stock}: ${price:.2f}")
    print("-----------------------------------------\n")

def build_portfolio():
    portfolio = {}
    display_available_stocks()
    print("Enter the stocks you own. Type 'done' when you are finished.")
    
    while True:
        symbol = input("Enter stock symbol (e.g., AAPL): ").strip().upper()
        
        if symbol == 'DONE':
            break
            
        if symbol not in STOCK_PRICES:
            print(f"Sorry, '{symbol}' is not in our system. Please try a supported stock.")
            continue
            
        try:
            quantity = int(input(f"How many shares of {symbol} do you own? "))
            if quantity < 0:
                print("Quantity cannot be negative.")
                continue
        except ValueError:
            print("Invalid input. Please enter a whole number for shares.")
            continue
            
        # Add or update the quantity in the portfolio
        portfolio[symbol] = portfolio.get(symbol, 0) + quantity
        print(f"Added {quantity} shares of {symbol}.\n")
        
    return portfolio

def calculate_and_display(portfolio):
    if not portfolio:
        print("\nYour portfolio is empty.")
        return None, 0

    print("\n================ YOUR PORTFOLIO ================")
    print(f"{'Stock':<10}{'Shares':<10}{'Price':<10}{'Total Value':<10}")
    print("-" * 45)
    
    grand_total = 0
    portfolio_summary = []

    for symbol, shares in portfolio.items():
        price = STOCK_PRICES[symbol]
        total_value = shares * price
        grand_total += total_value
        
        # Keep track of data for file exporting
        portfolio_summary.append([symbol, shares, price, total_value])
        
        print(f"{symbol:<10}{shares:<10}${price:<9.2f}${total_value:<10.2f}")
        
    print("-" * 45)
    print(f"{'TOTAL INVESTMENT VALUE:':<30}${grand_total:,.2f}")
    print("================================================")
    
    return portfolio_summary, grand_total

def save_to_file(portfolio_summary, grand_total):
    save_choice = input("\nWould you like to save this summary to a file? (csv/txt/no): ").strip().lower()
    
    if save_choice == 'csv':
        filename = "portfolio_summary.csv"
        with open(filename, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Stock Symbol", "Shares Owned", "Price per Share", "Total Value"])
            for row in portfolio_summary:
                writer.writerow([row[0], row[1], f"${row[2]:.2f}", f"${row[3]:.2f}"])
            writer.writerow([])
            writer.writerow(["Total Portfolio Value", "", "", f"${grand_total:,.2f}"])
        print(f"Portfolio successfully saved to {filename}!")
        
    elif save_choice == 'txt':
        filename = "portfolio_summary.txt"
        with open(filename, mode='w') as file:
            file.write("YOUR PORTFOLIO SUMMARY\n")
            file.write("=" * 45 + "\n")
            file.write(f"{'Stock':<10}{'Shares':<10}{'Price':<10}{'Total Value':<10}\n")
            file.write("-" * 45 + "\n")
            for row in portfolio_summary:
                file.write(f"{row[0]:<10}{row[1]:<10}${row[2]:<9.2f}${row[3]:<10.2f}\n")
            file.write("-" * 45 + "\n")
            file.write(f"TOTAL INVESTMENT VALUE: ${grand_total:,.2f}\n")
        print(f"Portfolio successfully saved to {filename}!")
    else:
        print("Summary not saved.")

# Main program execution
if __name__ == "__main__":
    print("Welcome to the Simple Stock Portfolio Tracker!")
    user_portfolio = build_portfolio()
    summary, total = calculate_and_display(user_portfolio)
    
    if summary:
        save_to_file(summary, total)
    print("\nThank you for using Stock Tracker. Goodbye!")