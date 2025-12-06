"""
Basic example of using the feed handler.
"""

from src.feed_handler import FeedHandler
from src.parser import MarketDataParser


def main():
    """Run basic feed handler example."""
    print("=" * 60)
    print("Market Data Feed Handler - Basic Example")
    print("=" * 60)
    print()
    
    # Define callbacks
    def on_tick(tick):
        print(f"[TICK] {tick['timestamp']} - {tick['symbol']}: ${tick['price']:.2f}")
    
    def on_trade(trade):
        print(f"[TRADE] {trade['timestamp']} - {trade['symbol']}: "
              f"${trade['price']:.2f} x {trade['quantity']}")
    
    def on_book_update(update):
        print(f"[BOOK] {update['timestamp']} - {update['symbol']}: "
              f"{update['type']} update")
        if update['type'] == 'snapshot':
            print(f"  Best bid: ${update['bids'][0]['price']:.2f}")
            print(f"  Best ask: ${update['asks'][0]['price']:.2f}")
    
    # Initialize feed handler
    handler = FeedHandler(
        on_tick=on_tick,
        on_trade=on_trade,
        on_book_update=on_book_update
    )
    
    # Parse snapshot
    print("Processing snapshot...")
    parser = MarketDataParser()
    snapshot = parser.parse_snapshot('data/sample_snapshot.json')
    handler.process_snapshot(snapshot)
    print()
    
    # Start streaming
    print("Starting tick stream...")
    print()
    handler.start_streaming('data/sample_ticks.csv', delay_ms=500)
    
    print()
    print("Feed processing complete!")


if __name__ == "__main__":
    main()

