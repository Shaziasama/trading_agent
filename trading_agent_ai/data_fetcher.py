
import pandas as pd
# import yfinance as yf

def fetch_data(ticker, start_date=None, end_date=None):
    """Fetches historical stock data from a local CSV file."""
    # data = yf.download(ticker, start=start_date, end=end_date)
    data = pd.read_csv('AAPL_data.csv', index_col='Date', parse_dates=True)
    if data.empty:
        raise ValueError(f"No data found for ticker {ticker} in the local file.")
    return data
