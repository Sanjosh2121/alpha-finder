# 📈 Alpha Finder: Quantitative Analysis of NSE Stocks

A quantitative finance tool built in Python to identify "Alpha"—the excess return of a stock relative to the risk-adjusted market benchmark (Nifty 50). This project specifically evaluates **Kalyan Jewellers (KALYANKJIL.NS)** and **Reliance Industries (RELIANCE.NS)**.

## 🚀 Key Features
* **Risk Metrics:** Automated calculation of **Beta**, **Sharpe Ratio**, and **Jensen's Alpha**.
* **Technical Analysis:** Integrated RSI, Bollinger Bands, and SMA (50/200) Golden Cross detection.
* **Market Benchmarking:** Direct comparison against the **Nifty 50 (^NSEI)** index using the Capital Asset Pricing Model (CAPM).
* **Visualizations:** Interactive Matplotlib charts showing price action, volatility bands, and moving averages.

## 📊 Sample Output (5-Year Analysis)
| Metric | Kalyan Jewellers |
| :--- | :--- |
| **Annualized Return** | ~51.62% |
| **Beta (Risk)** | 1.02 |
| **Jensen's Alpha** | **+42.41%** |
| **Sharpe Ratio** | 1.01 |

## 🛠️ Tech Stack
* **Python 3.x**
* **yfinance:** Real-time NSE data ingestion.
* **Pandas & NumPy:** Financial data manipulation.
* **Matplotlib:** Data visualization.

## ⚙️ How to Run
1. Clone the repo: `git clone https://github.com/YOUR_USERNAME/alpha-finder.git`
2. Install dependencies: `pip install -r requirements.txt`
3. Run the script: `python alpha_finder.py`

*Disclaimer: This tool is for educational purposes only and does not constitute financial advice.*