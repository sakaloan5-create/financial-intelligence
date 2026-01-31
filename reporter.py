"""
Report Generator Module
Generates comprehensive financial reports and visualizations.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
from config import Config

class ReportGenerator:
    def __init__(self):
        self.config = Config()
    
    def generate_comprehensive_report(self, analysis_results):
        """
        Generate a comprehensive financial report
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_dir = os.path.join(self.config.REPORTS_DIR, f"report_{timestamp}")
        os.makedirs(report_dir, exist_ok=True)
        
        # Generate summary report
        self._generate_summary_report(analysis_results, report_dir)
        
        # Generate visualizations
        self._generate_visualizations(analysis_results, report_dir)
        
        # Save raw data
        self._save_raw_data(analysis_results, report_dir)
        
        print(f"📊 Report generated in: {report_dir}")
    
    def _generate_summary_report(self, analysis_results, report_dir):
        """
        Generate text summary report
        """
        report_file = os.path.join(report_dir, "summary.txt")
        
        with open(report_file, 'w') as f:
            f.write("FINANCIAL INTELLIGENCE SYSTEM - COMPREHENSIVE REPORT\n")
            f.write("=" * 60 + "\n")
            f.write(f"Generated on: {datetime.now()}\n\n")
            
            # Market Trends
            f.write("MARKET TRENDS ANALYSIS\n")
            f.write("-" * 25 + "\n")
            for symbol, trend in analysis_results['market_trends'].items():
                if trend:
                    f.write(f"{symbol}: ${trend['current_price']:.2f} "
                           f"({trend['price_change_pct']:.2f}%)\n")
                    f.write(f"  Trend: {trend['trend']} | Volatility: {trend['volatility']:.4f}\n\n")
            
            # Predictions
            f.write("MARKET PREDICTIONS\n")
            f.write("-" * 20 + "\n")
            for symbol, pred in analysis_results['predictions'].items():
                if pred:
                    f.write(f"{symbol}: Predicted ${pred['predicted_price']:.2f} "
                           f"({pred['expected_change_pct']:.2f}% change)\n")
            
            f.write("\nNote: This is a placeholder report. Full implementation will include "
                   "economic analysis and news sentiment.\n")
    
    def _generate_visualizations(self, analysis_results, report_dir):
        """
        Generate charts and visualizations
        """
        # Create a simple price chart for top symbols
        symbols = list(analysis_results['market_trends'].keys())[:3]
        if symbols:
            fig, axes = plt.subplots(1, len(symbols), figsize=(15, 5))
            if len(symbols) == 1:
                axes = [axes]
            
            for i, symbol in enumerate(symbols):
                trend = analysis_results['market_trends'][symbol]
                if trend:
                    # Simple bar chart showing current price and prediction
                    prices = [trend['current_price']]
                    labels = ['Current']
                    
                    pred = analysis_results['predictions'].get(symbol)
                    if pred:
                        prices.append(pred['predicted_price'])
                        labels.append('Predicted')
                    
                    axes[i].bar(labels, prices)
                    axes[i].set_title(f'{symbol} Price')
                    axes[i].set_ylabel('Price ($)')
                    
                    # Add value labels on bars
                    for j, v in enumerate(prices):
                        axes[i].text(j, v + v*0.01, f'${v:.2f}', ha='center')
            
            plt.tight_layout()
            plt.savefig(os.path.join(report_dir, 'price_chart.png'))
            plt.close()
    
    def _save_raw_data(self, analysis_results, report_dir):
        """
        Save raw analysis data as JSON
        """
        import json
        
        raw_file = os.path.join(report_dir, "raw_analysis.json")
        with open(raw_file, 'w') as f:
            json.dump(analysis_results, f, indent=2, default=str)