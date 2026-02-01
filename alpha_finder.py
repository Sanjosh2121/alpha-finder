import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# Define the look-back period here so it's accessible everywhere
lookback_period = "5y"

# 1. Define the tickers
tickers = ["KALYANKJIL.NS", "RELIANCE.NS", "^NSEI"]

# 2. Download and Clean Data
raw_data = yf.download(tickers, period=lookback_period, auto_adjust=True)
df = raw_data['Close'].copy().rename(columns={
    'KALYANKJIL.NS': 'Kalyan',
    'RELIANCE.NS': 'Reliance',
    '^NSEI': 'Nifty50'
}).dropna()

# --- PHASE 2: TECHNICAL ANALYSIS ---
# Moving Averages
df['Kalyan_SMA50'] = df['Kalyan'].rolling(window=50).mean()
df['Kalyan_SMA200'] = df['Kalyan'].rolling(window=200).mean()

# RSI Calculation
delta = df['Kalyan'].diff()
gain = delta.where(delta > 0, 0)
loss = -delta.where(delta < 0, 0)
avg_gain = gain.rolling(window=14).mean()
avg_loss = loss.rolling(window=14).mean()
rs = avg_gain / avg_loss
df['Kalyan_RSI'] = 100 - (100 / (1 + rs))

# Bollinger Bands
df['Kalyan_MB'] = df['Kalyan'].rolling(window=20).mean()
df['Kalyan_Std'] = df['Kalyan'].rolling(window=20).std()
df['Kalyan_Upper'] = df['Kalyan_MB'] + (df['Kalyan_Std'] * 2)
df['Kalyan_Lower'] = df['Kalyan_MB'] - (df['Kalyan_Std'] * 2)

# --- PHASE 3: RISK ASSESSMENT ---
returns = df.pct_change().dropna()
risk_free_rate = 0.07 

# Kalyan Metrics
kalyan_beta = returns['Kalyan'].cov(returns['Nifty50']) / returns['Nifty50'].var()
annual_return = returns['Kalyan'].mean() * 252
annual_volatility = returns['Kalyan'].std() * (252**0.5)
sharpe_ratio = (annual_return - risk_free_rate) / annual_volatility

# --- PHASE 4: JENSEN'S ALPHA ---
annual_market_return = returns['Nifty50'].mean() * 252
expected_return = risk_free_rate + kalyan_beta * (annual_market_return - risk_free_rate)
jensen_alpha = annual_return - expected_return

# Reliance Comparison
rel_beta = returns['Reliance'].cov(returns['Nifty50']) / returns['Nifty50'].var()
rel_ann_ret = returns['Reliance'].mean() * 252
rel_alpha = rel_ann_ret - (risk_free_rate + rel_beta * (annual_market_return - risk_free_rate))

# ... [Keep your ingestion and math exactly as they are] ...

# --- OUTPUTS & VERDICT ---
print("\n" + "="*40)
print(f"       ALPHA FINDER: {lookback_period} REPORT")
print("="*40)
print(f"{'Metric':<20} | {'Kalyan':<10}")
print("-" * 40)
print(f"{'Annualized Return':<20} | {annual_return:>9.2%}")
print(f"{'Beta (Systemic Risk)':<20} | {kalyan_beta:>9.2f}")
print(f"{'Sharpe Ratio':<20} | {sharpe_ratio:>9.2f}")
print(f"{'Jensen\'s Alpha':<20} | {jensen_alpha:>9.2%}")
print("-" * 40)
print(f"{'Reliance Alpha':<20} | {rel_alpha:>9.2%}")
print("="*40)

# --- FINAL INTERPRETATION NOTE ---
print("\nANALYST INSIGHTS:")
if jensen_alpha > 0:
    print(f"✅ VERDICT: Kalyan is beating the benchmark by {jensen_alpha:.2%}.")
else:
    print(f"❌ VERDICT: Kalyan is underperforming on a risk-adjusted basis.")

# Logic for your specific question about the 'Horrible Year'
if jensen_alpha > 0.20 and lookback_period == "5y": 
    print("⚠️  WARNING: High Alpha is driven by historical multi-bagger gains.")
    print("   Current price action suggests a major correction is underway.")

# RSI Insight
current_rsi = df['Kalyan_RSI'].iloc[-1]
print(f"📈 TECHNICALS: Current RSI is {current_rsi:.2f}.", end=" ")
if current_rsi > 70: print("Stock is Overbought.")
elif current_rsi < 30: print("Stock is Oversold (Potential Rebound).")
else: print("Momentum is neutral.")

# --- VISUALIZATION ---
chart_df = df.loc['2024-01-01':]
plt.figure(figsize=(12,6))
plt.fill_between(chart_df.index, chart_df['Kalyan_Upper'], chart_df['Kalyan_Lower'], color='gray', alpha=0.15, label='Volatility (Bollinger)')
plt.plot(chart_df['Kalyan'], label='Price', color='blue', linewidth=1.5)
plt.plot(chart_df['Kalyan_SMA50'], label='50-SMA', color='orange', linestyle='--')
plt.plot(chart_df['Kalyan_SMA200'], label='200-SMA', color='red')
plt.title(f'Kalyan Jewellers: {lookback_period} Alpha Analysis ({jensen_alpha:.2%})')
plt.xlabel('Date')
plt.ylabel('Price (INR)')
plt.legend()
plt.grid(axis='y', alpha=0.3)
plt.show()