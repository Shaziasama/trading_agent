
from data_fetcher import fetch_data
from feature_engineer import create_features
from trading_agent import TradingAgent

if __name__ == "__main__":
    # Configuration
    TICKER = 'AAPL'

    try:
        # 1. Fetch Data
        print(f"Loading data for {TICKER} from local file...")
        stock_data = fetch_data(TICKER)

        # 2. Create Features
        print("Creating features...")
        featured_data = create_features(stock_data)

        # 3. Initialize and Train Trading Agent
        print("Initializing and training the trading agent...")
        agent = TradingAgent(featured_data)
        agent.train_model()

        # 4. Simulate Trading
        print("\nSimulating trading...")
        agent.simulate_trading()

    except Exception as e:
        print(f"An error occurred: {e}")

