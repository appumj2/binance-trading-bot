"""
Configuration settings for the Binance Futures Trading Bot
"""

# Default settings
DEFAULT_SYMBOL = "BTCUSDT"
DEFAULT_QUANTITY = 0.001
DEFAULT_TESTNET = True

# Order types
ORDER_TYPES = {
    'MARKET': 'MARKET',
    'LIMIT': 'LIMIT', 
    'STOP_LIMIT': 'STOP_LIMIT'
}

# Valid sides
VALID_SIDES = ['BUY', 'SELL']

# Logging configuration
LOG_FILE = 'trading_bot.log'
LOG_LEVEL = 'INFO'

# API settings
BINANCE_TESTNET_URL = 'https://testnet.binancefuture.com'

# Validation settings
MIN_QUANTITY = 0.000001
MAX_QUANTITY = 1000000  # Adjust based on your risk management
MIN_PRICE = 0.01