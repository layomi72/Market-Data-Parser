"""
Market data parser for L1/L2 order book snapshots and tick data.

Supports JSON snapshots and CSV tick data formats.
"""

import json
import pandas as pd
from typing import Dict, List, Optional
from datetime import datetime


class MarketDataParser:
    """
    Parser for market data in various formats.
    
    Handles:
    - L2 order book snapshots (JSON)
    - Tick data (CSV)
    - Trade data
    """
    
    def parse_snapshot(self, filepath: str) -> Dict:
        """
        Parse L2 order book snapshot from JSON file.
        
        Expected format:
        {
            "symbol": "AAPL",
            "timestamp": "2023-01-01T10:00:00",
            "bids": [{"price": 150.0, "quantity": 1000}, ...],
            "asks": [{"price": 150.1, "quantity": 800}, ...]
        }
        
        Args:
            filepath: Path to JSON snapshot file
            
        Returns:
            Dictionary with parsed snapshot data
        """
        with open(filepath, 'r') as f:
            data = json.load(f)
        
        # Validate required fields
        required_fields = ['symbol', 'timestamp', 'bids', 'asks']
        for field in required_fields:
            if field not in data:
                raise ValueError(f"Missing required field: {field}")
        
        # Parse timestamp
        if isinstance(data['timestamp'], str):
            data['timestamp'] = datetime.fromisoformat(data['timestamp'])
        
        # Validate bid/ask structure
        self._validate_levels(data['bids'], 'bids')
        self._validate_levels(data['asks'], 'asks')
        
        return data
    
    def parse_ticks(self, filepath: str) -> pd.DataFrame:
        """
        Parse tick data from CSV file.
        
        Expected columns: timestamp, symbol, price, quantity, type
        
        Args:
            filepath: Path to CSV tick file
            
        Returns:
            DataFrame with tick data
        """
        df = pd.read_csv(filepath)
        
        # Validate required columns
        required_cols = ['timestamp', 'symbol', 'price']
        missing_cols = [col for col in required_cols if col not in df.columns]
        if missing_cols:
            raise ValueError(f"Missing required columns: {missing_cols}")
        
        # Parse timestamp
        if 'timestamp' in df.columns:
            df['timestamp'] = pd.to_datetime(df['timestamp'])
        
        # Validate data
        if (df['price'] <= 0).any():
            raise ValueError("Invalid price data: prices must be positive")
        
        return df
    
    def _validate_levels(self, levels: List[Dict], side: str) -> None:
        """
        Validate order book levels.
        
        Args:
            levels: List of level dictionaries
            side: 'bids' or 'asks'
        """
        if not isinstance(levels, list):
            raise ValueError(f"{side} must be a list")
        
        for i, level in enumerate(levels):
            if not isinstance(level, dict):
                raise ValueError(f"{side}[{i}] must be a dictionary")
            
            if 'price' not in level or 'quantity' not in level:
                raise ValueError(f"{side}[{i}] must have 'price' and 'quantity'")
            
            if level['price'] <= 0:
                raise ValueError(f"{side}[{i}] has invalid price")
            
            if level['quantity'] < 0:
                raise ValueError(f"{side}[{i}] has invalid quantity")
    
    def parse_trade(self, trade_data: Dict) -> Dict:
        """
        Parse a single trade message.
        
        Args:
            trade_data: Dictionary with trade information
            
        Returns:
            Normalized trade dictionary
        """
        required_fields = ['symbol', 'price', 'quantity', 'timestamp']
        for field in required_fields:
            if field not in trade_data:
                raise ValueError(f"Missing required field in trade: {field}")
        
        # Normalize timestamp
        if isinstance(trade_data['timestamp'], str):
            trade_data['timestamp'] = datetime.fromisoformat(trade_data['timestamp'])
        
        return trade_data

