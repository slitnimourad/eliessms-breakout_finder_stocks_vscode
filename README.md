# 📈 Stock Breakout Finder

Multi-Timeframe Breakout Scanner for US Stocks with Streamlit Dashboard and Backtesting Framework.

[![Python Version](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

---

## 🚀 Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/breakout-finder-stocks.git
cd breakout-finder-stocks

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: .\venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run tests
python tests/test_setup.py

# 5. Launch dashboard
streamlit run app.py
```

---

## 📁 Project Structure

```
breakout_finder_stocks/
│
├── 📂 src/                     # Source code (core modules)
│   ├── __init__.py
│   ├── config.py               # Configuration (tickers, timeframes, params)
│   ├── providers.py            # Data provider (yfinance)
│   ├── indicators.py           # Technical indicators (EMA, ATR, Donchian)
│   ├── session_filters.py      # US market sessions (RTH/premarket/afterhours)
│   ├── signals.py              # Breakout detection logic
│   ├── scanner.py              # Signal ranking and formatting
│   └── backtest.py             # Backtesting framework
│
├── 📂 tests/                   # Test suite
│   ├── __init__.py
│   ├── test_setup.py           # Environment validation
│   └── test_data_connection.py # Data connectivity tests
│
├── 📂 docs/                    # Documentation
│   ├── README.md               # Technical documentation
│   ├── IMPLEMENTATION.md       # Step-by-step setup guide
│   ├── QUICK_CHECKLIST.md      # 15-min installation checklist
│   ├── FRONTEND_GUIDE.md       # Dashboard usage guide
│   ├── DATA_ACCESS.md          # Data providers guide
│   ├── SETUP.md                # Git setup instructions
│   ├── FILE_STRUCTURE.md       # Project architecture
│   └── LICENSE                 # MIT License
│
├── 📂 .vscode/                 # VS Code configuration
│   ├── settings.json           # Editor settings
│   ├── launch.json             # Debug configurations
│   └── extensions.json         # Recommended extensions
│
├── 📄 main.py                  # CLI entry point
├── 📄 app.py                   # Streamlit dashboard entry point
├── 📄 requirements.txt         # Python dependencies
├── 📄 .gitignore               # Git exclusions
├── 📄 .env.example             # Environment variables template
└── 📄 README.md                # This file
```

---

## 🎯 Features

### 📡 Live Scanner
- Multi-timeframe analysis (5m, 15m, 60m, 1d, 1wk)
- HTF trend filter (EMA 50/200)
- LTF breakout triggers (Donchian channels)
- Volume confirmation (relative volume)
- US market session filters (premarket/RTH/afterhours)
- Real-time scanning with auto-refresh
- Interactive charts (Plotly)
- CSV export

### 📊 Backtesting
- Historical validation on 1-5 years of data
- Comprehensive metrics:
  - Win Rate, Profit Factor, Expectancy
  - Max Drawdown, Sharpe Ratio
  - Equity Curve
- Trade-by-trade analysis
- Parameter optimization
- Export detailed results

### 🎨 Dashboard (Streamlit)
- Professional web interface
- Two-tab layout (Scanner + Backtesting)
- Configuration via sidebar
- Visual signal cards
- Interactive data tables
- Real-time chart visualization

---

## 🛠️ Tech Stack

- **Python 3.10+**
- **yfinance** - Market data (no API key required)
- **pandas/numpy** - Data manipulation
- **streamlit** - Web dashboard
- **plotly** - Interactive charts

---

## 📚 Documentation

| Guide | Description | Duration |
|-------|-------------|----------|
| [QUICK_CHECKLIST.md](docs/QUICK_CHECKLIST.md) | Installation checklist | 15 min |
| [IMPLEMENTATION.md](docs/IMPLEMENTATION.md) | Complete setup guide | 1.5 hours |
| [FRONTEND_GUIDE.md](docs/FRONTEND_GUIDE.md) | Dashboard usage | 20 min |
| [DATA_ACCESS.md](docs/DATA_ACCESS.md) | Data providers comparison | 10 min |
| [SETUP.md](docs/SETUP.md) | Git configuration | 15 min |

---

## 🧪 Testing

```bash
# Test environment
python tests/test_setup.py

# Test data connectivity
python tests/test_data_connection.py

# Run scanner (CLI mode)
python main.py
```

---

## 🔧 VS Code Setup

### Recommended Extensions
- Python (ms-python.python)
- Pylance (ms-python.vscode-pylance)
- GitLens (eamodio.gitlens)
- Markdown All in One (yzhang.markdown-all-in-one)

### Debug Configurations
Press `F5` and select:
- **Python: Scanner CLI** - Run main.py
- **Python: Streamlit Dashboard** - Launch app.py
- **Python: Test Setup** - Run test suite

---

## 🚀 Usage

### CLI Mode
```bash
python main.py
```

### Dashboard Mode
```bash
streamlit run app.py
```
Open browser at `http://localhost:8501`

### Configuration
Edit `src/config.py`:
```python
# Customize tickers
tickers = ["AAPL", "MSFT", "NVDA", ...]

# Adjust sensitivity
min_break_pct = 0.001  # 0.1% breakout threshold

# Enable/disable filters
require_htf_bull_for_longs = True
```

---

## 📊 Example Output

```
=== STOCK BREAKOUT FINDER (MULTI-TF) ===
NVDA | LONG | tf=15m | score=5.50 | break=0.45% | entry=145.32 | VOL=✅ HTF=✅
AAPL | LONG | tf=60m | score=4.80 | break=0.32% | entry=178.90 | VOL=✅ HTF=✅
```

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see [docs/LICENSE](docs/LICENSE) for details.

---

## ⚠️ Disclaimer

This software is for educational purposes only. Do not use it for actual trading without proper testing and risk management. The authors are not responsible for any financial losses.

---

## 🆘 Support

- **Documentation**: See `docs/` folder
- **Issues**: Open a GitHub issue
- **Questions**: Check `docs/IMPLEMENTATION.md` troubleshooting section

---

## 🎯 Roadmap

- [x] Multi-timeframe scanner
- [x] Streamlit dashboard
- [x] Backtesting framework
- [x] CSV export
- [ ] Discord/Telegram alerts
- [ ] Alpaca integration (paper trading)
- [ ] Portfolio tracking
- [ ] Mobile app

---

**Made with ❤️ for algorithmic traders**
