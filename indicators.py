"""
indicators.py
This module calculates technical indicators.
"""

def calculate_moving_averages(data):
    """
    Adds SMA20 and SMA50 columns to the dataset.
    """
    data["SMA_20"] = data["Close"].rolling(window=20).mean()
    data["SMA_50"] = data["Close"].rolling(window=50).mean()
    return data
