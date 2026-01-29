from bot.logging_config import setup_logger

logger = setup_logger("orders", "orders.log")

def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol, side=side, type="MARKET", quantity=quantity
            )
        else:
            order = client.futures_create_order(
                symbol=symbol, side=side, type="LIMIT",
                quantity=quantity, price=price, timeInForce="GTC"
            )
        logger.info(order)
        return order
    except Exception as e:
        logger.error(str(e))
        raise
