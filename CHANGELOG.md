# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [1.0.0] - 2025-02-15

### 🎉 Initial Release

#### Added
- **Core Scanner**
  - Multi-timeframe breakout detection (5m, 15m, 60m, 1d, 1wk)
  - HTF trend filter using EMA 50/200
  - LTF breakout triggers using Donchian channels (55-period)
  - Volume confirmation with relative volume (RVOL)
  - US market session filters (premarket/RTH/afterhours)
  - Signal scoring and ranking system

- **Streamlit Dashboard**
  - Two-tab interface (Scanner + Backtesting)
  - Interactive configuration sidebar
  - Top signals display cards
  - Comprehensive data table with sorting/filtering
  - Real-time chart visualization with Plotly
  - CSV export functionality
  - Auto-refresh capability (30s intervals)

- **Backtesting Framework**
  - Historical validation on 1-5 years of data
  - Comprehensive performance metrics:
    - Win Rate, Profit Factor, Expectancy
    - Average Win/Loss, Max Drawdown
    - Sharpe Ratio, Equity Curve
  - Trade-by-trade analysis with exit reasons
  - Parameter optimization interface
  - Results export (CSV)

- **Data Provider**
  - yfinance integration (no API key required)
  - Support for daily and intraday timeframes
  - Automatic timezone handling (US/Eastern)
  - Data normalization and cleaning

- **Technical Indicators**
  - Simple Moving Average (SMA)
  - Exponential Moving Average (EMA)
  - Average True Range (ATR)
  - Donchian Channels (High/Low)
  - True Range calculation

- **Documentation**
  - Comprehensive README with quick start
  - IMPLEMENTATION.md (step-by-step guide)
  - QUICK_CHECKLIST.md (15-min installation)
  - FRONTEND_GUIDE.md (dashboard usage)
  - DATA_ACCESS.md (providers comparison)
  - SETUP.md (Git configuration)
  - FILE_STRUCTURE.md (project architecture)
  - CONTRIBUTING.md (contribution guidelines)

- **Testing**
  - Environment validation (test_setup.py)
  - Data connectivity tests (test_data_connection.py)
  - Module import verification

- **VS Code Integration**
  - Debug configurations (launch.json)
  - Editor settings (settings.json)
  - Recommended extensions (extensions.json)

- **Configuration**
  - Centralized config file (config.py)
  - Adjustable parameters:
    - Tickers list
    - Timeframes (long/short)
    - Breakout thresholds
    - Volume requirements
    - Session filters
    - HTF trend filters

#### Technical Details
- Python 3.10+ support
- Clean project structure (src/, tests/, docs/)
- Type hints throughout
- Comprehensive docstrings
- MIT License

---

## [Unreleased]

### Planned Features
- Discord webhook alerts
- Telegram bot notifications
- Alpaca paper trading integration
- Portfolio tracking
- Enhanced backtesting with walk-forward analysis
- Multi-strategy support
- Risk management module
- Performance analytics dashboard
- Mobile app (Flutter)

---

## Version History

- **1.0.0** (2025-02-15) - Initial release

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on proposing changes.

---

## Support

For questions, bug reports, or feature requests, please open an issue on GitHub.
