import pandas as pd

def simulate_trading(data, initial_balance=100000):
    balance = initial_balance
    shares = 0
    portfolio_values = []
    trades = []

    for i in range(len(data)):

        price = data["Close"].iloc[i]

        # Skip rows where values are not numbers
        if pd.isna(price):
            continue

        sma20 = data["SMA_20"].iloc[i]
        sma50 = data["SMA_50"].iloc[i]

        # Skip rows with NaN moving averages
        if pd.isna(sma20) or pd.isna(sma50):
            portfolio_values.append((data.index[i], balance))
            continue

        price = float(price)
        sma20 = float(sma20)
        sma50 = float(sma50)

        # Buy condition
        if sma20 > sma50 and shares == 0:
            shares = int(balance // price)
            balance -= shares * price
            trades.append(("BUY", data.index[i], price))

        # Sell condition
        elif sma20 < sma50 and shares > 0:
            balance += shares * price
            shares = 0
            trades.append(("SELL", data.index[i], price))

        portfolio_value = balance + shares * price
        portfolio_values.append((data.index[i], portfolio_value))

    final_price = float(data["Close"].iloc[-1])
    final_value = balance + shares * final_price
    profit = final_value - initial_balance

    return trades, profit, portfolio_values
