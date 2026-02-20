"""
report_generator.py
Generates CSV report of portfolio values.
"""

import pandas as pd

def save_portfolio_report(symbol, portfolio_values):
    df = pd.DataFrame(portfolio_values, columns=["Date", "Portfolio Value"])
    df["Profit"] = df["Portfolio Value"] - df["Portfolio Value"].iloc[0]

    filename = f"{symbol}_trading_report.csv"
    df.to_csv(filename, index=False)

    print(f"Report saved: {filename}")
