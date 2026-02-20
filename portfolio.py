"""
portfolio.py
Runs trading simulation for multiple stocks.
"""

from data_loader import load_stock_data
from indicators import calculate_moving_averages
from trading_agent import simulate_trading
from report_generator import save_portfolio_report

def run_portfolio(symbols):
    results = {}

    for symbol in symbols:
        data = load_stock_data(symbol)
        data = calculate_moving_averages(data)
        trades, profit, portfolio_values = simulate_trading(data)

        # Save CSV report
        save_portfolio_report(symbol, portfolio_values)

        results[symbol] = {
            "data": data,
            "trades": trades,
            "profit": profit,
            "portfolio_values": portfolio_values
        }

    return results
