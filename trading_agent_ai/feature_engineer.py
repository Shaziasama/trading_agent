
import pandas as pd

def create_features(data):
    """Creates features for the model."""
    data['SMA_50'] = data['Close'].rolling(window=50).mean()
    data['SMA_200'] = data['Close'].rolling(window=200).mean()
    data = data.dropna()
    return data
