"""
Financial Analyzer Module
Handles analysis of collected financial data.
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from config import Config

class FinancialAnalyzer:
    def __init__(self):
        self.config = Config()
    
    def analyze_market_trends(self, market_data):
        """
        Analyze market trends and patterns
        """
        trends = {}
        for symbol, data in market_data.items():
            if data is not None and not data.empty:
                # Calculate basic metrics
                current_price = data['Close'].iloc[-1]
                price_change = data['Close'].pct_change().iloc[-1]
                volatility = data['Close'].pct_change().std()
                moving_avg_50 = data['Close'].rolling(window=50).mean().iloc[-1]
                moving_avg_200 = data['Close'].rolling(window=200).mean().iloc[-1]
                
                trends[symbol] = {
                    'current_price': current_price,
                    'price_change_pct': price_change * 100,
                    'volatility': volatility,
                    'ma_50': moving_avg_50,
                    'ma_200': moving_avg_200,
                    'trend': 'bullish' if moving_avg_50 > moving_avg_200 else 'bearish'
                }
        
        return trends
    
    def predict_market_movement(self, market_data):
        """
        Predict future market movements using ML
        """
        predictions = {}
        for symbol, data in market_data.items():
            if data is not None and len(data) > 100:
                try:
                    # Prepare features
                    data['Returns'] = data['Close'].pct_change()
                    data['MA_10'] = data['Close'].rolling(10).mean()
                    data['MA_30'] = data['Close'].rolling(30).mean()
                    data['Volatility'] = data['Returns'].rolling(30).std()
                    
                    # Drop NaN values
                    data = data.dropna()
                    
                    if len(data) < 50:
                        continue
                    
                    # Features and target
                    features = ['Open', 'High', 'Low', 'Volume', 'MA_10', 'MA_30', 'Volatility']
                    X = data[features]
                    y = data['Close'].shift(-1)  # Next day's close
                    
                    # Remove last row (no target)
                    X = X[:-1]
                    y = y[:-1]
                    
                    # Train model
                    X_train, X_test, y_train, y_test = train_test_split(
                        X, y, test_size=0.2, random_state=42
                    )
                    
                    model = RandomForestRegressor(n_estimators=100, random_state=42)
                    model.fit(X_train, y_train)
                    
                    # Predict next day
                    last_features = X.iloc[-1:].values
                    prediction = model.predict(last_features)[0]
                    current_price = data['Close'].iloc[-1]
                    
                    predictions[symbol] = {
                        'predicted_price': prediction,
                        'current_price': current_price,
                        'expected_change_pct': ((prediction - current_price) / current_price) * 100
                    }
                except Exception as e:
                    print(f"Error predicting for {symbol}: {e}")
                    predictions[symbol] = None
        
        return predictions
    
    def analyze_all_data(self, market_data, economic_data, news_data):
        """
        Comprehensive analysis of all data sources
        """
        analysis_results = {
            'market_trends': self.analyze_market_trends(market_data),
            'predictions': self.predict_market_movement(market_data),
            'economic_analysis': self.analyze_economic_data(economic_data),
            'news_sentiment': self.analyze_news_sentiment(news_data)
        }
        return analysis_results
    
    def analyze_economic_data(self, economic_data):
        """
        Analyze economic indicators
        """
        # Placeholder for economic analysis
        return {'status': 'placeholder'}
    
    def analyze_news_sentiment(self, news_data):
        """
        Analyze news sentiment
        """
        # Placeholder for sentiment analysis
        return {'status': 'placeholder'}