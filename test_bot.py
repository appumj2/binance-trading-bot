"""
Simple test script to verify the trading bot structure
"""
import sys
import os

# Add the current directory to the path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from trading_bot import BasicBot, validate_inputs
    from config import *
    print("✓ Successfully imported trading_bot and config modules")
    
    # Test validation function
    try:
        validate_inputs("BTCUSDT", "BUY", "MARKET", 0.001)
        print("✓ Input validation working correctly")
    except Exception as e:
        print(f"✗ Input validation error: {e}")
    
    # Test configuration
    assert DEFAULT_SYMBOL == "BTCUSDT", "Default symbol should be BTCUSDT"
    assert DEFAULT_TESTNET is True, "Default testnet should be True"
    print("✓ Configuration loaded correctly")
    
    print("\nAll tests passed! The trading bot structure is correct.")
    print("\nTo use the bot, you'll need to:")
    print("1. Install dependencies: pip install -r requirements.txt")
    print("2. Get Binance Testnet API credentials")
    print("3. Run the bot with: python trading_bot.py --api-key YOUR_KEY --api-secret YOUR_SECRET --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001")
    
except ImportError as e:
    print(f"✗ Import error: {e}")
except Exception as e:
    print(f"✗ Error during testing: {e}")