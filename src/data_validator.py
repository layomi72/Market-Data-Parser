"""
Data validation and normalization for market data.

Ensures data integrity and consistency across the feed handler.
"""

from typing import Dict, List, Optional
from datetime import datetime


class DataValidator:
    """
    Validates and normalizes market data.
    
    Performs checks for:
    - Price validity
    - Quantity validity
    - Timestamp consistency
    - Order book level ordering
    """
    
    @staticmethod
    def validate_price(price: float, min_price: float = 0.0, max_price: float = 1e6) -> bool:
        """
        Validate price is within acceptable range.
        
        Args:
            price: Price to validate
            min_price: Minimum acceptable price
            max_price: Maximum acceptable price
            
        Returns:
            True if valid
        """
        return min_price < price <= max_price
    
    @staticmethod
    def validate_quantity(quantity: int, min_qty: int = 0) -> bool:
        """
        Validate quantity is non-negative.
        
        Args:
            quantity: Quantity to validate
            min_qty: Minimum acceptable quantity
            
        Returns:
            True if valid
        """
        return quantity >= min_qty
    
    @staticmethod
    def validate_order_book_levels(bids: List[Dict], asks: List[Dict]) -> bool:
        """
        Validate order book levels are properly ordered.
        
        Bids should be descending by price.
        Asks should be ascending by price.
        Best bid should be less than best ask.
        
        Args:
            bids: List of bid levels
            asks: List of ask levels
            
        Returns:
            True if valid
        """
        # Check bids are descending
        for i in range(len(bids) - 1):
            if bids[i]['price'] < bids[i + 1]['price']:
                return False
        
        # Check asks are ascending
        for i in range(len(asks) - 1):
            if asks[i]['price'] > asks[i + 1]['price']:
                return False
        
        # Check best bid < best ask (if both exist)
        if bids and asks:
            best_bid = bids[0]['price']
            best_ask = asks[0]['price']
            if best_bid >= best_ask:
                return False
        
        return True
    
    @staticmethod
    def normalize_timestamp(timestamp) -> datetime:
        """
        Normalize timestamp to datetime object.
        
        Args:
            timestamp: Timestamp (string, datetime, or int)
            
        Returns:
            datetime object
        """
        if isinstance(timestamp, datetime):
            return timestamp
        elif isinstance(timestamp, str):
            return datetime.fromisoformat(timestamp)
        elif isinstance(timestamp, (int, float)):
            return datetime.fromtimestamp(timestamp)
        else:
            raise ValueError(f"Unsupported timestamp type: {type(timestamp)}")
    
    @staticmethod
    def validate_trade(trade: Dict) -> bool:
        """
        Validate trade data.
        
        Args:
            trade: Trade dictionary
            
        Returns:
            True if valid
        """
        required_fields = ['symbol', 'price', 'quantity', 'timestamp']
        for field in required_fields:
            if field not in trade:
                return False
        
        if not DataValidator.validate_price(trade['price']):
            return False
        
        if not DataValidator.validate_quantity(trade['quantity']):
            return False
        
        return True

