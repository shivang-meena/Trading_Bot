from bot.client import BinanceClient
from bot.validators import validate_inputs
from bot.logging_config import logger

def place_order(client: BinanceClient, symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    
    try:
        # Validate inputs first
        validate_inputs(symbol, side, order_type, quantity, price)
        
        # Print order summary
        print("\n--- Order Request Summary ---")
        print(f"Symbol    : {symbol}")
        print(f"Side      : {side}")
        print(f"Type      : {order_type}")
        print(f"Quantity  : {quantity}")
        if price:
            print(f"Price     : {price}")
        print("-----------------------------\n")
        
        # Place the order
        response = client.place_order(
            symbol=symbol.upper(),
            side=side.upper(),
            order_type=order_type.upper(),
            quantity=quantity,
            price=price
        )
        
        # Print response details
        print("--- Order Response ---")
        print(f"Order ID     : {response.get('orderId', 'N/A')}")
        print(f"Status       : {response.get('status', 'N/A')}")
        print(f"Executed Qty : {response.get('executedQty', 'N/A')}")
        print(f"Avg Price    : {response.get('avgPrice', 'N/A')}")
        print("----------------------")
        print("✅ Order placed successfully!\n")
        
        return response
    
    except ValueError as e:
        print(f"\n❌ Validation Error: {e}\n")
        logger.error(f"Validation error: {e}")
    
    except Exception as e:
        print(f"\n❌ Failed to place order: {e}\n")
        logger.error(f"Order failed: {e}")