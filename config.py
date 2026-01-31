import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    # API Keys (set in .env file)
    ALPHA_VANTAGE_API_KEY = os.getenv('ALPHA_VANTAGE_API_KEY', '')
    FRED_API_KEY = os.getenv('FRED_API_KEY', '')
    NEWS_API_KEY = os.getenv('NEWS_API_KEY', '')
    
    # Data directories
    DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')
    REPORTS_DIR = os.path.join(os.path.dirname(__file__), 'reports')
    
    # Model parameters
    PREDICTION_DAYS = 30
    CONFIDENCE_LEVEL = 0.95
    
    @classmethod
    def ensure_directories(cls):
        """Ensure required directories exist"""
        os.makedirs(cls.DATA_DIR, exist_ok=True)
        os.makedirs(cls.REPORTS_DIR, exist_ok=True)