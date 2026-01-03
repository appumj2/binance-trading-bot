import json
from trading_bot import BasicBot, validate_inputs
import sys


def display_menu():
    """Display the main menu options"""
    print("\n" + "="*50)
    print("BINANCE FUTURES TRADING BOT")
    print("="*50)
    print("1. Place Market Order")
    print("2. Place Limit Order")
    print("3. Place Stop-Limit Order")
    print("4. Check Account Balance")
    print("5. Check Order Status")
    print("6. Cancel Order")
    print("7. Run in Demo Mode")
    print("8. Exit")
    print("="*50)


def get_user_input():
    """Get API credentials from user"""
    print("\nEnter your Binance Testnet API credentials:")
    api_key = input("API Key (or press Enter for demo): ").strip()
    api_secret = input("API Secret (or press Enter for demo): ").strip()
    
    if not api_key and not api_secret:
        return 'demo_key', 'demo_secret', True  # Use demo mode
    else:
        return api_key, api_secret, False  # Use real API


def place_market_order_interface(bot):
    """Interface for placing market orders"""
    print("\n--- Place Market Order ---")
    symbol = input("Enter symbol (e.g., BTCUSDT): ").strip().upper()
    side = input("Enter side (BUY/SELL): ").strip().upper()
    quantity = float(input("Enter quantity: "))
    
    try:
        validate_inputs(symbol, side, 'MARKET', quantity)
        order = bot.place_market_order(symbol, side, quantity)
        print(f"\nMarket order placed successfully!")
        print(f"Order ID: {order['orderId']}")
        print(f"Status: {order['status']}")
        print(f"Executed Quantity: {order['executedQty']}")
    except Exception as e:
        print(f"Error placing market order: {e}")


def place_limit_order_interface(bot):
    """Interface for placing limit orders"""
    print("\n--- Place Limit Order ---")
    symbol = input("Enter symbol (e.g., BTCUSDT): ").strip().upper()
    side = input("Enter side (BUY/SELL): ").strip().upper()
    quantity = float(input("Enter quantity: "))
    price = float(input("Enter limit price: "))
    
    try:
        validate_inputs(symbol, side, 'LIMIT', quantity, price)
        order = bot.place_limit_order(symbol, side, quantity, price)
        print(f"\nLimit order placed successfully!")
        print(f"Order ID: {order['orderId']}")
        print(f"Status: {order['status']}")
        print(f"Price: {order['price']}")
    except Exception as e:
        print(f"Error placing limit order: {e}")


def place_stop_limit_order_interface(bot):
    """Interface for placing stop-limit orders"""
    print("\n--- Place Stop-Limit Order ---")
    symbol = input("Enter symbol (e.g., BTCUSDT): ").strip().upper()
    side = input("Enter side (BUY/SELL): ").strip().upper()
    quantity = float(input("Enter quantity: "))
    stop_price = float(input("Enter stop price: "))
    limit_price = float(input("Enter limit price: "))
    
    try:
        validate_inputs(symbol, side, 'STOP_LIMIT', quantity, limit_price)
        order = bot.place_stop_limit_order(symbol, side, quantity, stop_price, limit_price)
        print(f"\nStop-limit order placed successfully!")
        print(f"Order ID: {order['orderId']}")
        print(f"Status: {order['status']}")
        print(f"Stop Price: {order['stopPrice']}")
        print(f"Limit Price: {order['price']}")
    except Exception as e:
        print(f"Error placing stop-limit order: {e}")


def check_account_balance_interface(bot):
    """Interface for checking account balance"""
    print("\n--- Account Balance ---")
    try:
        account_info = bot.get_account_info()
        print("\nAccount Balance Information:")
        for balance in account_info['assets']:
            if float(balance['walletBalance']) > 0:
                print(f"Asset: {balance['asset']}, Balance: {balance['walletBalance']}")
        
        print("\nPositions:")
        for position in account_info['positions']:
            if float(position['positionAmt']) != 0:
                print(f"Symbol: {position['symbol']}, Amount: {position['positionAmt']}, "
                      f"Unrealized PnL: {position['unRealizedProfit']}")
    except Exception as e:
        print(f"Error fetching account info: {e}")


def check_order_status_interface(bot):
    """Interface for checking order status"""
    print("\n--- Check Order Status ---")
    symbol = input("Enter symbol (e.g., BTCUSDT): ").strip().upper()
    order_id = int(input("Enter order ID: "))
    
    try:
        order_status = bot.get_order_status(symbol, order_id)
        print(f"\nOrder Status: {order_status['status']}")
        print(f"Symbol: {order_status['symbol']}")
        print(f"Side: {order_status['side']}")
        print(f"Type: {order_status['type']}")
        print(f"Original Quantity: {order_status['origQty']}")
        print(f"Executed Quantity: {order_status['executedQty']}")
        print(f"Cumulative Quote Quantity: {order_status['cummulativeQuoteQty']}")
    except Exception as e:
        print(f"Error fetching order status: {e}")


def cancel_order_interface(bot):
    """Interface for cancelling an order"""
    print("\n--- Cancel Order ---")
    symbol = input("Enter symbol (e.g., BTCUSDT): ").strip().upper()
    order_id = int(input("Enter order ID to cancel: "))
    
    try:
        result = bot.cancel_order(symbol, order_id)
        print(f"\nOrder cancelled successfully!")
        print(f"Order ID: {result['orderId']}")
        print(f"Status: {result['status']}")
    except Exception as e:
        print(f"Error cancelling order: {e}")


def run_demo_mode():
    """Run the bot in demo mode"""
    print("\n--- Demo Mode ---")
    print("Running in demo mode with simulated API calls...")
    
    try:
        bot = BasicBot('demo_key', 'demo_secret', testnet=True, demo_mode=True)
        print("Demo mode initialized successfully!")
        
        while True:
            print("\nDemo Mode Menu:")
            print("1. Place Market Order (Demo)")
            print("2. Place Limit Order (Demo)")
            print("3. Place Stop-Limit Order (Demo)")
            print("4. Check Account Balance (Demo)")
            print("5. Check Order Status (Demo)")
            print("6. Cancel Order (Demo)")
            print("7. Return to Main Menu")
            
            choice = input("\nEnter your choice (1-7): ").strip()
            
            if choice == '1':
                place_market_order_interface(bot)
            elif choice == '2':
                place_limit_order_interface(bot)
            elif choice == '3':
                place_stop_limit_order_interface(bot)
            elif choice == '4':
                check_account_balance_interface(bot)
            elif choice == '5':
                check_order_status_interface(bot)
            elif choice == '6':
                cancel_order_interface(bot)
            elif choice == '7':
                break
            else:
                print("Invalid choice! Please enter a number between 1-7.")
            
            input("\nPress Enter to continue...")
        
    except Exception as e:
        print(f"Error in demo mode: {e}")


def main():
    print("Welcome to the Binance Futures Trading Bot!")
    
    while True:
        display_menu()
        choice = input("\nEnter your choice (1-8): ").strip()
        
        if choice in ['1', '2', '3', '4', '5', '6']:
            # Get API credentials
            api_key, api_secret, demo_mode = get_user_input()
            
            # Initialize bot
            try:
                bot = BasicBot(api_key, api_secret, testnet=True, demo_mode=demo_mode)
                if demo_mode:
                    print("Connected to demo mode successfully!")
                else:
                    print("Connected to Binance Testnet successfully!")
            except Exception as e:
                print(f"Failed to connect: {e}")
                continue
            
            # Execute the selected action
            if choice == '1':
                place_market_order_interface(bot)
            elif choice == '2':
                place_limit_order_interface(bot)
            elif choice == '3':
                place_stop_limit_order_interface(bot)
            elif choice == '4':
                check_account_balance_interface(bot)
            elif choice == '5':
                check_order_status_interface(bot)
            elif choice == '6':
                cancel_order_interface(bot)
        
        elif choice == '7':
            run_demo_mode()
        
        elif choice == '8':
            print("Thank you for using the Binance Futures Trading Bot!")
            break
        
        else:
            print("Invalid choice! Please enter a number between 1-8.")
        
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()