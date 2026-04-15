from bot.logging_config import logger

VALID_SIDES = ["BUY", "SELL"]
VALID_ORDER_TYPES = ["MARKET", "LIMIT"]

def validate_inputs(symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    
    if not symbol:
        logger.error("Symbol cannot be empty")
        raise ValueError("Symbol cannot be empty")
    
    if side.upper() not in VALID_SIDES:
        logger.error(f"Invalid side: {side}. Must be BUY or SELL")
        raise ValueError(f"Invalid side: {side}. Must be BUY or SELL")
    
    if order_type.upper() not in VALID_ORDER_TYPES:
        logger.error(f"Invalid order type: {order_type}. Must be MARKET or LIMIT")
        raise ValueError(f"Invalid order type: {order_type}. Must be MARKET or LIMIT")
    
    if quantity <= 0:
        logger.error("Quantity must be greater than 0")
        raise ValueError("Quantity must be greater than 0")
    
    if order_type.upper() == "LIMIT":
        if price is None:
            logger.error("Price is required for LIMIT orders")
            raise ValueError("Price is required for LIMIT orders")
        if price <= 0:
            logger.error("Price must be greater than 0")
            raise ValueError("Price must be greater than 0")
    
    logger.info(f"Inputs validated: symbol={symbol}, side={side}, type={order_type}, qty={quantity}, price={price}")
    return True