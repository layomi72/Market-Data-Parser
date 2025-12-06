"""
Real-time feed handler with callback system for market data processing.

Simulates streaming market data and triggers callbacks for ticks, trades, and book updates.
"""

import pandas as pd
import time
from typing import Callable, Optional, Dict, List
from datetime import datetime

from .parser import MarketDataParser
from .data_validator import DataValidator


class FeedHandler:
    """
    Real-time market data feed handler.
    
    Processes market data snapshots and streaming updates,
    triggering callbacks for various events.
    """
    
    def __init__(self,
                 on_tick: Optional[Callable] = None,
                 on_trade: Optional[Callable] = None,
                 on_book_update: Optional[Callable] = None):
        """
        Initialize feed handler with callbacks.
        
        Args:
            on_tick: Callback for price ticks (called with tick dict)
            on_trade: Callback for trades (called with trade dict)
            on_book_update: Callback for order book updates (called with update dict)
        """
        self.on_tick = on_tick
        self.on_trade = on_trade
        self.on_book_update = on_book_update
        
        self.parser = MarketDataParser()
        self.validator = DataValidator()
        
        self.current_book = None
        self.is_streaming = False
    
    def process_snapshot(self, snapshot: Dict) -> None:
        """
        Process an order book snapshot.
        
        Args:
            snapshot: Parsed snapshot dictionary
        """
        # Validate snapshot
        if not self.validator.validate_order_book_levels(
            snapshot['bids'], snapshot['asks']
        ):
            raise ValueError("Invalid order book snapshot: levels not properly ordered")
        
        # Store current book state
        self.current_book = snapshot.copy()
        
        # Trigger book update callback
        if self.on_book_update:
            self.on_book_update({
                'type': 'snapshot',
                'symbol': snapshot['symbol'],
                'timestamp': snapshot['timestamp'],
                'bids': snapshot['bids'],
                'asks': snapshot['asks']
            })
    
    def process_tick(self, tick: Dict) -> None:
        """
        Process a single tick update.
        
        Args:
            tick: Tick data dictionary
        """
        # Validate tick
        if not self.validator.validate_trade(tick):
            raise ValueError("Invalid tick data")
        
        # Normalize timestamp
        tick['timestamp'] = self.validator.normalize_timestamp(tick['timestamp'])
        
        # Determine tick type
        tick_type = tick.get('type', 'quote')
        
        # Trigger appropriate callback
        if tick_type == 'trade' and self.on_trade:
            self.on_trade(tick)
        elif self.on_tick:
            self.on_tick(tick)
        
        # Update order book if this is a quote
        if tick_type == 'quote' and self.current_book:
            self._update_book_from_tick(tick)
    
    def _update_book_from_tick(self, tick: Dict) -> None:
        """
        Update order book from a quote tick.
        
        Args:
            tick: Quote tick with price and quantity
        """
        if not self.current_book:
            return
        
        # This is a simplified update - in reality, you'd need
        # to know which side (bid/ask) and level to update
        # For now, just trigger a book update callback
        if self.on_book_update:
            self.on_book_update({
                'type': 'update',
                'symbol': tick['symbol'],
                'timestamp': tick['timestamp'],
                'price': tick['price'],
                'quantity': tick.get('quantity', 0)
            })
    
    def start_streaming(self, 
                       tick_file: str, 
                       delay_ms: int = 100,
                       real_time: bool = False) -> None:
        """
        Start streaming ticks from a file.
        
        Args:
            tick_file: Path to CSV file with tick data
            delay_ms: Delay between ticks in milliseconds (for simulation)
            real_time: If True, use actual timestamps for timing
        """
        if self.is_streaming:
            raise RuntimeError("Feed handler is already streaming")
        
        self.is_streaming = True
        
        # Load tick data
        ticks_df = self.parser.parse_ticks(tick_file)
        
        # Process ticks
        prev_timestamp = None
        for _, row in ticks_df.iterrows():
            if not self.is_streaming:
                break
            
            tick = row.to_dict()
            
            # Calculate delay
            if real_time and prev_timestamp is not None:
                time_diff = (tick['timestamp'] - prev_timestamp).total_seconds()
                if time_diff > 0:
                    time.sleep(time_diff)
            else:
                time.sleep(delay_ms / 1000.0)
            
            # Process tick
            self.process_tick(tick)
            
            prev_timestamp = tick['timestamp']
        
        self.is_streaming = False
    
    def stop_streaming(self) -> None:
        """Stop the streaming feed."""
        self.is_streaming = False
    
    def get_current_book(self) -> Optional[Dict]:
        """
        Get current order book state.
        
        Returns:
            Current order book snapshot or None
        """
        return self.current_book.copy() if self.current_book else None

