# 📈 Trading Strategy Backtesting Dashboard

A comprehensive Streamlit web application for backtesting trading strategies with real-time data fetching, technical analysis, and detailed performance reporting.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.46+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## 🚀 Features

- **📊 Real-time Data Fetching**: Download and store historical stock data using Yahoo Finance API
- **📈 Strategy Backtesting**: Test Moving Average Crossover and Buy & Hold strategies
- **📉 Technical Indicators**: RSI (Relative Strength Index) with customizable periods
- **📋 Performance Analytics**: Comprehensive metrics including Sharpe ratio, max drawdown, win rate
- **📊 Interactive Charts**: Price charts with buy/sell signals, moving averages, and equity curves
- **💾 Data Export**: Export results to CSV and Excel formats
- **🔄 Session Management**: Reset dashboard for new analysis sessions

## 🛠️ Tech Stack

- **Frontend**: Streamlit
- **Backend**: Python 3.8+
- **Database**: SQLite with SQLAlchemy ORM
- **Data Source**: Yahoo Finance (yfinance)
- **Analytics**: pandas, numpy, matplotlib
- **Export**: openpyxl for Excel reports

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Quick Start

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/trading-backtest-dashboard.git
   cd trading-backtest-dashboard
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python -m streamlit run app.py
   ```
   
   **Alternative (if streamlit is in PATH):**
   ```bash
   streamlit run app.py
   ```

4. **Access the dashboard:**
   Open your browser and navigate to `http://localhost:8501`

## 🎯 Usage Guide

### 1. **Data Download**
- Enter a stock symbol (e.g., AAPL, MSFT, GOOGL) in the sidebar
- Select start and end dates for data collection
- Click "Download & Store Data" to fetch and store historical prices

### 2. **Strategy Configuration**
- Choose your target symbol for backtesting
- Set the backtest date range
- Adjust moving average windows:
  - **Short MA**: 5-50 periods (default: 20)
  - **Long MA**: 10-200 periods (default: 50)
- Configure RSI period: 2-30 periods (default: 14)

### 3. **Running Backtests**
- Click "Run Backtest" to execute the analysis
- View real-time results and performance metrics
- Analyze charts and trade signals

### 4. **Results Analysis**
- **📊 Performance Metrics**: Cumulative return, Sharpe ratio, max drawdown, win rate
- **📈 Price Chart**: Price action with moving averages and buy/sell signals
- **📉 RSI Chart**: Momentum indicator with overbought/oversold levels
- **📊 Equity Curve**: Strategy performance vs. buy & hold comparison
- **📋 Trade List**: Complete trade history with dates and prices
- **📈 Trade Statistics**: Trade count, average gain/loss, holding periods

### 5. **Data Export**
- **CSV Export**: Download trade lists and backtest data
- **Excel Export**: Comprehensive reports with multiple sheets
- **Chart Screenshots**: Save visualizations for presentations

## 📊 Trading Strategies & Indicators

### Implemented Strategies
- **📈 Moving Average Crossover**
  - **Logic**: Buy when short MA crosses above long MA, sell when it crosses below
  - **Parameters**: Configurable short (5-50) and long (10-200) periods
  - **Best for**: Trending markets with clear directional movement

- **📊 Buy & Hold**
  - **Logic**: Purchase at start date, hold until end date
  - **Purpose**: Benchmark comparison for strategy performance
  - **Best for**: Long-term market performance evaluation

### Technical Indicators
- **📉 RSI (Relative Strength Index)**
  - **Range**: 0-100 scale
  - **Overbought**: >70 (potential sell signal)
  - **Oversold**: <30 (potential buy signal)
  - **Neutral**: 30-70 range

## 📈 Performance Metrics Explained

| Metric | Description | Interpretation |
|--------|-------------|----------------|
| **Cumulative Return** | Total percentage gain/loss | Higher is better |
| **Sharpe Ratio** | Risk-adjusted return | >1.0 is good, >2.0 is excellent |
| **Max Drawdown** | Largest peak-to-trough decline | Lower is better (less risk) |
| **Win Rate** | Percentage of profitable trades | >50% is generally positive |

## 🛠️ Project Structure

```
trading-backtest-dashboard/
├── app.py                 # Main Streamlit application
├── backtest.py           # Trading strategy implementations
├── data_fetch.py         # Data downloading and storage
├── db.py                 # Database operations
├── requirements.txt      # Python dependencies
├── historical_data.db    # SQLite database (auto-created)
└── README.md            # This file
```

## 🚨 Troubleshooting

### Common Issues

**Issue**: `streamlit` command not found
```bash
# Solution: Use Python module syntax
python -m streamlit run app.py
```

**Issue**: Database errors or corrupted data
```bash
# Solution: Delete database and restart
rm historical_data.db
python -m streamlit run app.py
```

**Issue**: Missing dependencies
```bash
# Solution: Reinstall requirements
pip install -r requirements.txt
```

**Issue**: No data found for symbol
- Verify the symbol exists on Yahoo Finance
- Check if the date range contains trading days
- Ensure data was downloaded first

### Performance Tips
- Use shorter date ranges for faster backtesting
- Download data in chunks for large date ranges
- Clear browser cache if charts don't load properly

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Setup
```bash
git clone https://github.com/yourusername/trading-backtest-dashboard.git
cd trading-backtest-dashboard
pip install -r requirements.txt
python -m streamlit run app.py
```

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Yahoo Finance](https://finance.yahoo.com/) for providing free market data
- [Streamlit](https://streamlit.io/) for the amazing web framework
- [yfinance](https://github.com/ranaroussi/yfinance) for the Python API wrapper

## 📞 Support

If you encounter any issues or have questions:
- Open an issue on GitHub
- Check the troubleshooting section above
- Review the Streamlit documentation

---

**⭐ Star this repository if you found it helpful!** 