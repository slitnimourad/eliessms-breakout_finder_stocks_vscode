# Contributing to Stock Breakout Finder

First off, thank you for considering contributing to Stock Breakout Finder! 🎉

## 📋 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How Can I Contribute?](#how-can-i-contribute)
- [Development Setup](#development-setup)
- [Pull Request Process](#pull-request-process)
- [Coding Standards](#coding-standards)

---

## 📜 Code of Conduct

Be respectful, constructive, and professional in all interactions.

---

## 🤝 How Can I Contribute?

### Reporting Bugs
- Check existing issues first
- Use the bug report template
- Include Python version, OS, and error logs

### Suggesting Features
- Check roadmap in README.md
- Open an issue with [FEATURE] tag
- Explain use case and benefits

### Code Contributions
- Fix bugs
- Add new indicators
- Improve documentation
- Add tests

---

## 🛠️ Development Setup

```bash
# 1. Fork and clone
git clone https://github.com/YOUR_USERNAME/breakout-finder-stocks.git
cd breakout-finder-stocks

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run tests
python tests/test_setup.py
```

---

## 🔄 Pull Request Process

1. **Create Branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make Changes**
   - Follow coding standards (see below)
   - Add tests if applicable
   - Update documentation

3. **Test Changes**
   ```bash
   python tests/test_setup.py
   python main.py  # Verify CLI works
   streamlit run app.py  # Verify dashboard works
   ```

4. **Commit**
   ```bash
   git add .
   git commit -m "feat: add amazing feature"
   ```
   
   Use conventional commits:
   - `feat:` New feature
   - `fix:` Bug fix
   - `docs:` Documentation
   - `test:` Tests
   - `refactor:` Code refactoring
   - `style:` Formatting

5. **Push and Create PR**
   ```bash
   git push origin feature/your-feature-name
   ```

6. **PR Checklist**
   - [ ] Tests pass
   - [ ] Documentation updated
   - [ ] Code follows style guide
   - [ ] Commits are clean
   - [ ] PR description is clear

---

## 📏 Coding Standards

### Python Style
- Follow PEP 8
- Use type hints
- Maximum line length: 88 characters (Black formatter)
- Use docstrings for functions/classes

### Example
```python
def calculate_indicator(
    df: pd.DataFrame,
    period: int = 14
) -> pd.Series:
    """
    Calculate technical indicator.
    
    Args:
        df: Price data with OHLCV columns
        period: Lookback period
        
    Returns:
        Indicator values as pandas Series
    """
    # Implementation
    pass
```

### File Structure
- Core logic in `src/`
- Tests in `tests/`
- Documentation in `docs/`
- Entry points at root level

### Imports
```python
# Standard library
import sys
from typing import List

# Third-party
import pandas as pd
import numpy as np

# Local
from src.config import Config
from src.signals import Signal
```

---

## 🧪 Testing

All new features should include tests:

```python
# tests/test_new_feature.py
def test_new_indicator():
    df = create_sample_data()
    result = new_indicator(df, period=14)
    assert len(result) == len(df)
    assert not result.isna().any()
```

---

## 📝 Documentation

- Update README.md if adding major features
- Add docstrings to all functions
- Update relevant guides in `docs/`
- Add examples for new functionality

---

## 🎯 Priority Areas

We especially welcome contributions in:

1. **New Indicators**
   - RSI, MACD, Bollinger Bands
   - Custom indicators

2. **Data Providers**
   - Alpaca integration
   - Polygon.io support
   - IBKR connector

3. **Alerts**
   - Discord webhooks
   - Telegram bot
   - Email notifications

4. **Testing**
   - Unit tests
   - Integration tests
   - Performance tests

---

## ❓ Questions?

Open an issue with [QUESTION] tag or check existing discussions.

---

**Thank you for contributing! 🚀**
