# Financial Intelligence System

An automated financial analysis and intelligence system that collects market data, economic indicators, and news sentiment to provide comprehensive financial insights and predictions.

## 🚀 Features

- **Automated Data Collection**: Real-time market data, economic indicators, and financial news
- **Market Analysis**: Technical analysis, trend identification, and volatility assessment  
- **Machine Learning Predictions**: Price movement predictions using ensemble methods
- **Comprehensive Reporting**: Automated report generation with visualizations
- **Modular Architecture**: Easy to extend and customize

## 📋 Requirements

- Python 3.8+
- See `requirements.txt` for dependencies

## ⚡ Quick Start

```bash
# Clone the repository
git clone https://github.com/sakaloan5-create/financial-intelligence.git
cd financial-intelligence

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables (optional)
cp .env.example .env
# Edit .env with your API keys

# Run the system
python main.py
```

## 🔧 Configuration

Create a `.env` file with your API keys:

```env
ALPHA_VANTAGE_API_KEY=your_alpha_vantage_key
FRED_API_KEY=your_fred_api_key  
NEWS_API_KEY=your_news_api_key
```

## 📁 Project Structure

```
financial-intelligence/
├── main.py              # Main entry point
├── config.py            # Configuration management
├── data_collector.py    # Data collection module
├── analyzer.py          # Financial analysis module
├── reporter.py          # Report generation module
├── requirements.txt     # Python dependencies
├── .env.example         # Environment template
├── data/                # Raw data storage
└── reports/             # Generated reports
```

## 🤖 Usage

The system runs automatically and generates reports in the `reports/` directory:

```python
from main import main
main()
```

## 📊 Sample Output

Reports include:
- Market trend analysis
- Price predictions with confidence intervals
- Economic indicator analysis
- News sentiment scores
- Visual charts and graphs

## 🛠️ Extending the System

The modular design makes it easy to add new features:

1. **New Data Sources**: Extend `DataCollector` class
2. **New Analysis Methods**: Add methods to `FinancialAnalyzer`
3. **Custom Reports**: Modify `ReportGenerator` or create new report types

## 📜 License

MIT License - see LICENSE file for details.

## 🙏 Acknowledgments

- Yahoo Finance API (via yfinance)
- Alpha Vantage API
- FRED Economic Data API
- News API
- scikit-learn for machine learning