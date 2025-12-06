"""
Connector to integrate feed handler with order book.

Automatically updates order book as market data arrives.
"""

from typing import Optional, Dict, List
from .feed_handler import FeedHandler


class OrderBookConnector:
    """
    Connects feed handler to an order book for automatic updates.
    
    This is a simplified interface - in a real system, you'd connect
    to your actual order book implementation.
    """
    
    def __init__(self, order_book=None):
        """
        Initialize connector.
        
        Args:
            order_book: Order book instance to connect to (optional)
        """
        self.order_book = order_book
        self.feed_handler = None
    
    def connect_feed_handler(self, feed_handler: FeedHandler) -> None:
        """
        Connect a feed handler to this connector.
        
        Args:
            feed_handler: Feed handler instance
        """
        self.feed_handler = feed_handler
        
        # Set up callbacks to update order book
        original_on_book_update = feed_handler.on_book_update
        
        def on_book_update(update: Dict):
            if self.order_book:
                self._update_order_book(update)
            if original_on_book_update:
                original_on_book_update(update)
        
        feed_handler.on_book_update = on_book_update
    
    def _update_order_book(self, update: Dict) -> None:
        """
        Update order book from market data update.
        
        Args:
            update: Book update dictionary
        """
        if not self.order_book:
            return
        
        if update['type'] == 'snapshot':
            # Full snapshot - clear and rebuild
            self._apply_snapshot(update)
        elif update['type'] == 'update':
            # Incremental update
            self._apply_update(update)
    
    def _apply_snapshot(self, snapshot: Dict) -> None:
        """
        Apply full snapshot to order book.
        
        Args:
            snapshot: Snapshot dictionary
        """
        # This would integrate with your actual order book
        # For now, it's a placeholder showing the interface
        pass
    
    def _apply_update(self, update: Dict) -> None:
        """
        Apply incremental update to order book.
        
        Args:
            update: Update dictionary
        """
        # This would integrate with your actual order book
        # For now, it's a placeholder showing the interface
        pass
    
    def set_order_book(self, order_book) -> None:
        """
        Set the order book instance.
        
        Args:
            order_book: Order book instance
        """
        self.order_book = order_book

