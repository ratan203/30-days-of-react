import pandas as pd
import numpy as np

def run_simulation():
    # 1. Simulate 60 days of Bitcoin price data
    np.random.seed(60)
    days = 60
    initial_price = 50000
    volatility = 0.05  # 5% daily volatility
    drift = 0.001

    prices = [initial_price]
    for _ in range(1, days):
        daily_return = np.random.normal(drift, volatility)
        prices.append(prices[-1] * np.exp(daily_return))

    dates = pd.date_range(start="2023-01-01", periods=days)
    df = pd.DataFrame({'Date': dates, 'Price': prices})
    df.set_index('Date', inplace=True)

    # 2. Calculate 7-day and 30-day Moving Averages
    df['7_day_MA'] = df['Price'].rolling(window=7).mean()
    df['30_day_MA'] = df['Price'].rolling(window=30).mean()

    # 3. Implement 'Golden Cross' trading algorithm
    portfolio_usd = 10000.0
    portfolio_btc = 0.0
    initial_value = portfolio_usd

    print("--- Daily Ledger ---")

    for i in range(1, len(df)):
        current_date = df.index[i].strftime('%Y-%m-%d')
        price = df['Price'].iloc[i]

        # We need both MAs to be valid
        if pd.isna(df['30_day_MA'].iloc[i-1]) or pd.isna(df['30_day_MA'].iloc[i]):
            continue

        ma7_prev = df['7_day_MA'].iloc[i-1]
        ma7_curr = df['7_day_MA'].iloc[i]
        ma30_prev = df['30_day_MA'].iloc[i-1]
        ma30_curr = df['30_day_MA'].iloc[i]

        # Golden Cross (Buy signal)
        if ma7_prev <= ma30_prev and ma7_curr > ma30_curr:
            if portfolio_usd > 0:
                btc_to_buy = portfolio_usd / price
                portfolio_btc += btc_to_buy
                portfolio_usd = 0.0
                print(f"[{current_date}] BUY  {btc_to_buy:.6f} BTC at ${price:.2f}")

        # Death Cross (Sell signal)
        elif ma7_prev >= ma30_prev and ma7_curr < ma30_curr:
            if portfolio_btc > 0:
                usd_to_receive = portfolio_btc * price
                portfolio_usd += usd_to_receive
                print(f"[{current_date}] SELL {portfolio_btc:.6f} BTC at ${price:.2f} (Value: ${usd_to_receive:.2f})")
                portfolio_btc = 0.0

    # Final Portfolio Performance
    final_price = df['Price'].iloc[-1]
    final_value = portfolio_usd + (portfolio_btc * final_price)

    print("\n--- Final Portfolio Performance ---")
    print(f"Initial Portfolio Value: ${initial_value:.2f}")
    print(f"Final Portfolio Value:   ${final_value:.2f}")
    print(f"Total Return:            {((final_value - initial_value) / initial_value) * 100:.2f}%")

if __name__ == "__main__":
    run_simulation()
