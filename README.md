# Market Data Parser & Real-Time Feed Handler

A real-time market data feed handler and parser for processing L1/L2 order book snapshots and tick data. Demonstrates understanding of trading infrastructure and data ingestion pipelines.

## Overview

This project implements a complete market data processing system that can parse order book snapshots, handle streaming updates, and provide callbacks for real-time trading applications. It simulates a live market data feed and can be integrated with trading systems.

## Features

- **L1/L2 Order Book Parsing**: Parse order book snapshots with bid/ask levels
- **Tick Data Processing**: Handle trade ticks and quote updates
- **Streaming Simulation**: Simulate real-time feed with configurable update rates
- **Callback System**: Event-driven architecture with onTick, onTrade, onBookUpdate callbacks
- **Order Book Integration**: Connect feed handler to order book for live updates
- **Data Validation**: Validate and normalize incoming market data

## Project Structure

```
market-data-feed/
├── src/
│   ├── parser.py           # Market data parser for L1/L2 snapshots
│   ├── feed_handler.py     # Real-time feed handler with callbacks
│   ├── order_book_connector.py  # Connector to order book
│   └── data_validator.py   # Data validation and normalization
├── data/
│   ├── sample_snapshot.json    # Sample L2 order book snapshot
│   └── sample_ticks.csv        # Sample tick data
├── examples/
│   ├── basic_feed.py       # Basic feed handler example
│   └── orderbook_integration.py  # Integration with order book
├── requirements.txt
└── README.md
```

## Installation

```bash
pip install -r requirements.txt
```

## Quick Start

```python
from src.feed_handler import FeedHandler
from src.parser import MarketDataParser

# Initialize feed handler with callbacks
def on_tick(tick):
    print(f"New tick: {tick}")

def on_trade(trade):
    print(f"Trade executed: {trade}")

def on_book_update(book_update):
    print(f"Order book updated: {book_update}")

handler = FeedHandler(
    on_tick=on_tick,
    on_trade=on_trade,
    on_book_update=on_book_update
)

# Parse and process market data
parser = MarketDataParser()
snapshot = parser.parse_snapshot('data/sample_snapshot.json')

# Start feed simulation
handler.process_snapshot(snapshot)
handler.start_streaming('data/sample_ticks.csv')
```

## Architecture

### Data Flow

1. **Parsing**: Raw market data (JSON/CSV) is parsed into structured format
2. **Validation**: Data is validated for integrity and completeness
3. **Processing**: Feed handler processes updates and triggers callbacks
4. **Integration**: Can connect to order book for live updates

### Callback System

The feed handler uses an event-driven architecture:
- **onTick**: Called for every price update
- **onTrade**: Called when a trade occurs
- **onBookUpdate**: Called when order book levels change

### Order Book Integration

The feed handler can be connected to an order book to automatically update bid/ask levels as market data arrives.

## Data Formats

### L2 Order Book Snapshot (JSON)
```json
{
  "symbol": "AAPL",
  "timestamp": "2023-01-01T10:00:00",
  "bids": [
    {"price": 150.0, "quantity": 1000},
    {"price": 149.9, "quantity": 500}
  ],
  "asks": [
    {"price": 150.1, "quantity": 800},
    {"price": 150.2, "quantity": 600}
  ]
}
```

### Tick Data (CSV)
```csv
timestamp,symbol,price,quantity,type
2023-01-01T10:00:01,AAPL,150.05,100,trade
2023-01-01T10:00:02,AAPL,150.10,200,quote
```

## Performance Considerations

- Efficient parsing with minimal allocations
- Streaming processing for large datasets
- Configurable update rates for simulation
- Memory-efficient data structures

## Future Enhancements

- WebSocket feed support
- Multiple symbol handling
- Data compression/decompression
- Historical data replay
- Performance metrics and latency tracking
- Integration with exchange APIs

## License

Open source for educational and portfolio purposes.

