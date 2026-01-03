import logging
import json
from binance import Client
import time
from typing import Dict, Optional, Any
import argparse
import sys
from config import *


class BasicBot:
    def __init__(self, api_key, api_secret, testnet=True, demo_mode=False):
        """
        Initialize the trading bot with Binance API credentials
        """
        self.api_key = api_key
        self.api_secret = api_secret
        self.testnet = testnet
        self.demo_mode = demo_mode
        
        if not demo_mode:
            # Initialize Binance client
            self.client = Client(api_key, api_secret)
            
            # Set testnet mode
            if testnet:
                self.client.FUTURES_URL = BINANCE_TESTNET_URL
                # Note: We won't modify the API version attributes as they're read-only
        else:
            self.client = None
        
        # Setup logging
        self.setup_logging()
    
    def setup_logging(self):
        """Setup logging configuration"""
        logging.basicConfig(
            level=getattr(logging, LOG_LEVEL),
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(LOG_FILE),
                logging.StreamHandler(sys.stdout)
            ]
        )
        self.logger = logging.getLogger(__name__)
    
    def place_market_order(self, symbol: str, side: str, quantity: float) -> Dict:
        """
        Place a market order on Binance Futures
        """
        try:
            self.logger.info(f"Placing market order - Symbol: {symbol}, Side: {side}, Quantity: {quantity}")
            
            if self.demo_mode:
                # Simulate a successful order in demo mode
                order = {
                    'orderId': 123456789,
                    'symbol': symbol,
                    'side': side,
                    'type': 'MARKET',
                    'time': int(time.time() * 1000),
                    'status': 'FILLED',
                    'price': '41000.00',
                    'origQty': str(quantity),
                    'executedQty': str(quantity),
                    'cummulativeQuoteQty': str(quantity * 41000.00),
                    'timeInForce': 'GTC'
                }
                self.logger.info(f"Demo mode - Market order simulated: {json.dumps(order, indent=2)}")
                return order
            else:
                if self.client is None:
                    raise Exception("Client not initialized")
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type='MARKET',
                    quantity=quantity
                )
                self.logger.info(f"Market order placed successfully: {json.dumps(order, indent=2)}")
                return order
            
        except Exception as e:
            self.logger.error(f"Error placing market order: {str(e)}")
            raise
    
    def place_limit_order(self, symbol: str, side: str, quantity: float, price: float) -> Dict:
        """
        Place a limit order on Binance Futures
        """
        try:
            self.logger.info(f"Placing limit order - Symbol: {symbol}, Side: {side}, Quantity: {quantity}, Price: {price}")
            
            if self.demo_mode:
                # Simulate a successful order in demo mode
                order = {
                    'orderId': 123456790,
                    'symbol': symbol,
                    'side': side,
                    'type': 'LIMIT',
                    'time': int(time.time() * 1000),
                    'status': 'NEW',
                    'price': str(price),
                    'origQty': str(quantity),
                    'executedQty': '0',
                    'cummulativeQuoteQty': '0',
                    'timeInForce': 'GTC'
                }
                self.logger.info(f"Demo mode - Limit order simulated: {json.dumps(order, indent=2)}")
                return order
            else:
                if self.client is None:
                    raise Exception("Client not initialized")
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type='LIMIT',
                    quantity=quantity,
                    price=str(price),
                    timeInForce='GTC'
                )
                self.logger.info(f"Limit order placed successfully: {json.dumps(order, indent=2)}")
                return order
            
        except Exception as e:
            self.logger.error(f"Error placing limit order: {str(e)}")
            raise
    
    def place_stop_limit_order(self, symbol: str, side: str, quantity: float, stop_price: float, limit_price: float) -> Dict:
        """
        Place a stop-limit order (Bonus feature)
        """
        try:
            self.logger.info(f"Placing stop-limit order - Symbol: {symbol}, Side: {side}, Quantity: {quantity}, Stop Price: {stop_price}, Limit Price: {limit_price}")
            
            if self.demo_mode:
                # Simulate a successful order in demo mode
                order = {
                    'orderId': 123456791,
                    'symbol': symbol,
                    'side': side,
                    'type': 'STOP',
                    'time': int(time.time() * 1000),
                    'status': 'NEW',
                    'price': str(limit_price),
                    'stopPrice': str(stop_price),
                    'origQty': str(quantity),
                    'executedQty': '0',
                    'cummulativeQuoteQty': '0',
                    'timeInForce': 'GTC'
                }
                self.logger.info(f"Demo mode - Stop-limit order simulated: {json.dumps(order, indent=2)}")
                return order
            else:
                if self.client is None:
                    raise Exception("Client not initialized")
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type='STOP',
                    quantity=quantity,
                    stopPrice=str(stop_price),
                    price=str(limit_price),
                    timeInForce='GTC'
                )
                self.logger.info(f"Stop-limit order placed successfully: {json.dumps(order, indent=2)}")
                return order
            
        except Exception as e:
            self.logger.error(f"Error placing stop-limit order: {str(e)}")
            raise
    
    def get_account_info(self) -> Dict:
        """
        Get account balance and position information
        """
        try:
            self.logger.info("Fetching account information")
            
            if self.demo_mode:
                # Simulate account info in demo mode
                account_info = {
                    'assets': [
                        {'asset': 'USDT', 'walletBalance': '10000.00000000', 'unrealizedProfit': '0.00000000', 'marginBalance': '10000.00000000'},
                        {'asset': 'BTC', 'walletBalance': '0.50000000', 'unrealizedProfit': '0.00000000', 'marginBalance': '0.50000000'}
                    ],
                    'positions': [
                        {'symbol': 'BTCUSDT', 'positionAmt': '0.10000000', 'unRealizedProfit': '25.32000000'},
                        {'symbol': 'ETHUSDT', 'positionAmt': '0.00000000', 'unRealizedProfit': '0.00000000'}
                    ]
                }
                self.logger.info(f"Demo mode - Account info simulated")
                return account_info
            else:
                if self.client is None:
                    raise Exception("Client not initialized")
                account_info = self.client.futures_account()
                self.logger.info(f"Account info fetched successfully")
                return account_info
        except Exception as e:
            self.logger.error(f"Error fetching account info: {str(e)}")
            raise
    
    def get_order_status(self, symbol: str, order_id: int) -> Dict:
        """
        Get the status of a specific order
        """
        try:
            self.logger.info(f"Fetching order status for order ID: {order_id}, Symbol: {symbol}")
            
            if self.demo_mode:
                # Simulate order status in demo mode
                order_status = {
                    'orderId': order_id,
                    'symbol': symbol,
                    'status': 'FILLED',
                    'type': 'MARKET',
                    'side': 'BUY',
                    'origQty': '0.001',
                    'executedQty': '0.001',
                    'cummulativeQuoteQty': '41.00',
                    'time': int(time.time() * 1000),
                    'updateTime': int(time.time() * 1000)
                }
                self.logger.info(f"Demo mode - Order status simulated: {order_status['status']}")
                return order_status
            else:
                if self.client is None:
                    raise Exception("Client not initialized")
                order_status = self.client.futures_get_order(
                    symbol=symbol,
                    orderId=order_id
                )
                self.logger.info(f"Order status fetched: {order_status['status']}")
                return order_status
        except Exception as e:
            self.logger.error(f"Error fetching order status: {str(e)}")
            raise
    
    def cancel_order(self, symbol: str, order_id: int) -> Dict:
        """
        Cancel a specific order
        """
        try:
            self.logger.info(f"Cancelling order ID: {order_id}, Symbol: {symbol}")
            
            if self.demo_mode:
                # Simulate order cancellation in demo mode
                result = {
                    'orderId': order_id,
                    'symbol': symbol,
                    'status': 'CANCELED',
                    'time': int(time.time() * 1000)
                }
                self.logger.info(f"Demo mode - Order cancelled successfully")
                return result
            else:
                if self.client is None:
                    raise Exception("Client not initialized")
                result = self.client.futures_cancel_order(
                    symbol=symbol,
                    orderId=order_id
                )
                self.logger.info(f"Order cancelled successfully")
                return result
        except Exception as e:
            self.logger.error(f"Error cancelling order: {str(e)}")
            raise


def validate_inputs(symbol: str, side: str, order_type: str, quantity: float, price: Optional[float] = None) -> bool:
    """
    Validate user inputs before placing orders
    """
    # Validate symbol
    if not symbol or not isinstance(symbol, str) or len(symbol) < 3:
        raise ValueError("Invalid symbol. Symbol must be a string with at least 3 characters.")
    
    # Validate side
    if side.upper() not in VALID_SIDES:
        raise ValueError(f"Invalid side. Must be one of: {VALID_SIDES}")
    
    # Validate order type
    if order_type.upper() not in ORDER_TYPES.values():
        raise ValueError(f"Invalid order type. Must be one of: {list(ORDER_TYPES.values())}")
    
    # Validate quantity
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")
    
    if quantity < MIN_QUANTITY or quantity > MAX_QUANTITY:
        raise ValueError(f"Quantity must be between {MIN_QUANTITY} and {MAX_QUANTITY}")
    
    # Validate price for limit orders
    if order_type.upper() in ['LIMIT', 'STOP_LIMIT']:
        if price is None or price <= 0:
            raise ValueError("Price must be provided and greater than 0 for limit orders")
        if price < MIN_PRICE:
            raise ValueError(f"Price must be at least {MIN_PRICE} for limit orders")
    
    return True


def main():
    parser = argparse.ArgumentParser(description='Binance Futures Trading Bot')
    parser.add_argument('--api-key', required=False, default='demo_key', help='Binance API Key (use --demo for demo mode)')
    parser.add_argument('--api-secret', required=False, default='demo_secret', help='Binance API Secret (use --demo for demo mode)')
    parser.add_argument('--symbol', required=True, help='Trading symbol (e.g., BTCUSDT)')
    parser.add_argument('--side', required=True, choices=VALID_SIDES, help='Order side (BUY or SELL)')
    parser.add_argument('--type', required=True, choices=list(ORDER_TYPES.keys()), 
                       help='Order type (MARKET, LIMIT, or STOP_LIMIT)')
    parser.add_argument('--quantity', type=float, required=True, help='Order quantity')
    parser.add_argument('--price', type=float, help='Order price (required for LIMIT and STOP_LIMIT orders)')
    parser.add_argument('--stop-price', type=float, help='Stop price (required for STOP_LIMIT orders)')
    parser.add_argument('--demo', action='store_true', help='Run in demo mode without real API calls')
    
    args = parser.parse_args()
    
    # Validate inputs
    try:
        validate_inputs(args.symbol, args.side, args.type, args.quantity, args.price)
    except ValueError as e:
        print(f"Input validation error: {e}")
        sys.exit(1)
    
    # Initialize bot
    bot = BasicBot(args.api_key, args.api_secret, testnet=True, demo_mode=args.demo)
    
    try:
        order = None  # Initialize order variable to avoid unbound error
        
        # Place the appropriate order based on type
        if args.type.upper() == 'MARKET':
            order = bot.place_market_order(args.symbol, args.side, args.quantity)
        elif args.type.upper() == 'LIMIT':
            if args.price is None:
                raise ValueError("Price is required for LIMIT orders")
            order = bot.place_limit_order(args.symbol, args.side, args.quantity, args.price)
        elif args.type.upper() == 'STOP_LIMIT':
            if args.price is None or args.stop_price is None:
                raise ValueError("Both price and stop-price are required for STOP_LIMIT orders")
            order = bot.place_stop_limit_order(args.symbol, args.side, args.quantity, args.stop_price, args.price)
        
        if order is not None:
            print(f"Order placed successfully: {json.dumps(order, indent=2)}")
        
        # Show account info after placing order
        account_info = bot.get_account_info()
        print(f"Account info: {json.dumps(account_info, indent=2)[:500]}...")  # Limit output length
        
    except Exception as e:
        print(f"Error executing trade: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()