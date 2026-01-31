#!/usr/bin/env python3
"""
Financial Intelligence System
Main entry point for the automated financial analysis system.
"""

import os
import sys
from datetime import datetime

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import Config
from data_collector import DataCollector
from analyzer import FinancialAnalyzer
from reporter import ReportGenerator

def main():
    """Main execution function"""
    print(f"🚀 Starting Financial Intelligence System at {datetime.now()}")
    
    # Ensure directories exist
    Config.ensure_directories()
    
    try:
        # Initialize components
        collector = DataCollector()
        analyzer = FinancialAnalyzer()
        reporter = ReportGenerator()
        
        # Collect data
        print("📊 Collecting financial data...")
        market_data = collector.collect_market_data()
        economic_data = collector.collect_economic_data()
        news_data = collector.collect_news_data()
        
        # Analyze data
        print("🔍 Analyzing financial data...")
        analysis_results = analyzer.analyze_all_data(
            market_data, economic_data, news_data
        )
        
        # Generate reports
        print("📄 Generating reports...")
        reporter.generate_comprehensive_report(analysis_results)
        
        print("✅ Financial Intelligence System completed successfully!")
        
    except Exception as e:
        print(f"❌ Error in Financial Intelligence System: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()