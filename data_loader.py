"""
data_loader.py
This module downloads historical stock data using yfinance.
"""

import yfinance as yf

def load_stock_data(symbol, period="6mo"):
    data = yf.download(symbol, period=period, auto_adjust=True)

    # If columns are multi-index (sometimes happens), flatten them
    if hasattr(data.columns, "levels"):
        data.columns = data.columns.get_level_values(0)

    data.dropna(inplace=True)
    return data
