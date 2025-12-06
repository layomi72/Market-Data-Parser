"""
Example of integrating feed handler with order book.
"""

from src.feed_handler import FeedHandler
from src.parser import MarketDataParser
from src.order_book_connector import OrderBookConnector


class SimpleOrderBook:
    """Simple order book for demonstration."""
    
    def __init__(self):
        self.bids = []
        self.asks = []
    
    def update_from_snapshot(self, snapshot):
        """Update from snapshot."""
        self.bids = snapshot['bids'].copy()
        self.asks = snapshot['asks'].copy()
        print(f"Order book updated: {len(self.bids)} bid levels, {len(self.asks)} ask levels")
    
    def get_best_bid(self):
        """Get best bid price."""
        return self.bids[0]['price'] if self.bids else None
    
    def get_best_ask(self):
        """Get best ask price."""
        return self.asks[0]['price'] if self.asks else None


def main():
    """Run order book integration example."""
    print("=" * 60)
    print("Market Data Feed Handler - Order Book Integration")
    print("=" * 60)
    print()
    
    # Create order book
    order_book = SimpleOrderBook()
    
    # Create connector
    connector = OrderBookConnector(order_book)
    
    # Create feed handler
    handler = FeedHandler(
        on_book_update=lambda update: print(f"Book update: {update['type']}")
    )
    
    # Connect feed handler to order book
    connector.connect_feed_handler(handler)
    
    # Process snapshot
    parser = MarketDataParser()
    snapshot = parser.parse_snapshot('data/sample_snapshot.json')
    handler.process_snapshot(snapshot)
    
    # Update order book manually (since connector is simplified)
    order_book.update_from_snapshot(snapshot)
    
    print(f"Best bid: ${order_book.get_best_bid():.2f}")
    print(f"Best ask: ${order_book.get_best_ask():.2f}")
    print(f"Spread: ${order_book.get_best_ask() - order_book.get_best_bid():.2f}")


if __name__ == "__main__":
    main()

