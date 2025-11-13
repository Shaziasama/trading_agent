import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

class TradingAgent:
    def __init__(self, data):
        self.data = data
        self.model = RandomForestClassifier(n_estimators=100, random_state=42)

    def train_model(self):
        """Trains the machine learning model."""
        self.data['Target'] = np.where(self.data['Close'].shift(-1) > self.data['Close'], 1, 0)
        self.data = self.data.dropna()

        features = ['SMA_50', 'SMA_200']
        target = 'Target'

        X_train, X_test, y_train, y_test = train_test_split(
            self.data[features],
            self.data[target],
            test_size=0.2,
            random_state=42
        )

        self.model.fit(X_train, y_train)
        predictions = self.model.predict(X_test)
        print(f"Model Accuracy: {accuracy_score(y_test, predictions)}")

    def simulate_trading(self):
        """Simulates trading based on the model's predictions."""
        initial_cash = 10000
        cash = initial_cash
        shares = 0
        
        self.data['Prediction'] = self.model.predict(self.data[['SMA_50', 'SMA_200']])

        for i in range(len(self.data)):
            # Buy signal
            if self.data['Prediction'].iloc[i] == 1 and cash > self.data['Close'].iloc[i]:
                shares_to_buy = cash // self.data['Close'].iloc[i]
                shares += shares_to_buy
                cash -= shares_to_buy * self.data['Close'].iloc[i]
                print(f"Buying {shares_to_buy} shares at {self.data['Close'].iloc[i]}")

            # Sell signal
            elif self.data['Prediction'].iloc[i] == 0 and shares > 0:
                cash += shares * self.data['Close'].iloc[i]
                print(f"Selling {shares} shares at {self.data['Close'].iloc[i]}")
                shares = 0

        final_portfolio_value = cash + (shares * self.data['Close'].iloc[-1])
        print(f"\nInitial Portfolio Value: ${initial_cash}")
        print(f"Final Portfolio Value: ${final_portfolio_value:.2f}")
        print(f"Profit/Loss: ${final_portfolio_value - initial_cash:.2f}")

