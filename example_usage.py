"""
Example usage of the Binance Futures Trading Bot
This script demonstrates how to use the trading bot with different order types
"""

from trading_bot import BasicBot
import os


def main():
    # Get API credentials from environment variables or input
    api_key = input("Enter your Binance Testnet API Key: ")
    api_secret = input("Enter your Binance Testnet API Secret: ")
    
    # Initialize the bot
    bot = BasicBot(api_key, api_secret, testnet=True)
    
    print("Binance Futures Trading Bot Example")
    print("===================================")
    
    try:
        # Display account info
        print("\n1. Fetching account information...")
        account_info = bot.get_account_info()
        print(f"Account fetched successfully. Total assets: {len(account_info['assets'])}")
        
        # Example: Place a market order
        print("\n2. Placing a market order...")
        # NOTE: This is commented out to prevent accidental execution
        # market_order = bot.place_market_order("BTCUSDT", "BUY", 0.001)
        # print(f"Market order placed: {market_order['orderId']}")
        
        # Example: Place a limit order
        print("\n3. Placing a limit order...")
        # NOTE: This is commented out to prevent accidental execution
        # limit_order = bot.place_limit_order("BTCUSDT", "BUY", 0.001, 40000)
        # print(f"Limit order placed: {limit_order['orderId']}")
        
        # Example: Place a stop-limit order
        print("\n4. Placing a stop-limit order...")
        # NOTE: This is commented out to prevent accidental execution
        # stop_limit_order = bot.place_stop_limit_order("BTCUSDT", "BUY", 0.001, 41000, 42000)
        # print(f"Stop-limit order placed: {stop_limit_order['orderId']}")
        
        print("\nExamples completed! Uncomment the order placement lines to actually place orders.")
        print("Remember to use your Binance Testnet account for testing.")
        
    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()