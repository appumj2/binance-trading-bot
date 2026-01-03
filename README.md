# Binance Futures Trading Bot

A simplified trading bot for Binance Futures Testnet that allows placing market, limit, and stop-limit orders with a command-line interface.

## Features

- Place market, limit, and stop-limit orders on Binance Futures Testnet
- Support for both buy and sell order sides
- Command-line interface for easy interaction
- Comprehensive logging of API requests, responses, and errors
- Account balance and position tracking
- Order status checking and cancellation
- Input validation for all parameters

## Requirements

- Python 3.7+
- Binance Testnet account with API credentials

## Installation

1. Clone this repository
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Setup

1. Register and activate a Binance Testnet account at https://testnet.binancefuture.com
2. Generate API credentials in your testnet account
3. Make sure you're using the testnet (not the live exchange)

## Usage

### Option 1: Direct command-line usage

```bash
python trading_bot.py --api-key YOUR_API_KEY --api-secret YOUR_API_SECRET --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

Parameters:
- `--api-key`: Your Binance API key
- `--api-secret`: Your Binance API secret
- `--symbol`: Trading symbol (e.g., BTCUSDT, ETHUSDT)
- `--side`: Order side (BUY or SELL)
- `--type`: Order type (MARKET, LIMIT, or STOP_LIMIT)
- `--quantity`: Order quantity
- `--price`: Order price (required for LIMIT and STOP_LIMIT orders)
- `--stop-price`: Stop price (required for STOP_LIMIT orders)

### Option 2: Interactive CLI interface

```bash
python cli_interface.py
```

This will start an interactive menu where you can:
- Place market orders
- Place limit orders
- Place stop-limit orders
- Check account balance
- Check order status
- Cancel orders

## Order Types

1. **Market Order**: Executes immediately at the best available price
2. **Limit Order**: Executes at a specified price or better
3. **Stop-Limit Order**: Places a limit order when the market price reaches a specified stop price

## Logging

All API requests, responses, and errors are logged to `trading_bot.log` file for debugging and monitoring purposes.

## Security

- Never share your API keys with anyone
- Store your API credentials securely
- The bot only uses the testnet, so no real funds are at risk during testing

## Example Usage

### Place a market buy order:
```bash
python trading_bot.py --api-key YOUR_API_KEY --api-secret YOUR_API_SECRET --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Place a limit sell order:
```bash
python trading_bot.py --api-key YOUR_API_KEY --api-secret YOUR_API_SECRET --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 40000
```

### Place a stop-limit order:
```bash
python trading_bot.py --api-key YOUR_API_KEY --api-secret YOUR_API_SECRET --symbol BTCUSDT --side BUY --type STOP_LIMIT --quantity 0.001 --price 42000 --stop-price 41000
```

## Error Handling

The bot includes comprehensive error handling for:
- Invalid input parameters
- API request failures
- Network connectivity issues
- Insufficient balance
- Invalid order parameters

All errors are logged to help with debugging and troubleshooting.