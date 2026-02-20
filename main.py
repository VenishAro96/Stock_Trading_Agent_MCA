"""
main.py
Entry point of the Stock Trading Agent.
Provides a menu-based interface for simulation.
"""

import matplotlib.pyplot as plt
from portfolio import run_portfolio

def plot_stock(data, trades, title):
    plt.figure(figsize=(12,6))
    plt.plot(data["Close"], label="Close Price")
    plt.plot(data["SMA_20"], label="SMA 20")
    plt.plot(data["SMA_50"], label="SMA 50")

    for trade in trades:
        action, date, price = trade
        if action == "BUY":
            plt.scatter(date, price, marker="^")
        else:
            plt.scatter(date, price, marker="v")

    plt.title(title)
    plt.legend()
    plt.show()

def plot_portfolio(portfolio_values, title):
    values = [v[1] for v in portfolio_values]

    plt.figure(figsize=(10,5))
    plt.plot(values)
    plt.title(title)
    plt.xlabel("Days")
    plt.ylabel("Portfolio Value")
    plt.show()

def menu():
    print("\n==== STOCK TRADING AGENT ====")
    print("1. Run simulation for TCS")
    print("2. Run simulation for Reliance")
    print("3. Run simulation for Infosys")
    print("4. Run simulation for All Stocks")
    print("5. Exit")

def main():
    while True:
        menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            symbols = ["TCS.NS"]
        elif choice == "2":
            symbols = ["RELIANCE.NS"]
        elif choice == "3":
            symbols = ["INFY.NS"]
        elif choice == "4":
            symbols = ["TCS.NS", "RELIANCE.NS", "INFY.NS"]
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Try again.")
            continue

        results = run_portfolio(symbols)

        total_profit = 0

        for symbol, result in results.items():
            print(f"\nStock: {symbol}")
            print("Profit:", result["profit"])
            total_profit += result["profit"]

            plot_stock(result["data"], result["trades"], f"{symbol} Trading Signals")
            plot_portfolio(result["portfolio_values"], f"{symbol} Portfolio Growth")

        print("\nTotal Portfolio Profit:", total_profit)

if __name__ == "__main__":
    main()
