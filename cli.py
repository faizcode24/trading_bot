import argparse
from bot.client import BinanceFuturesClient
from bot.orders import place_order
from bot.validators import validate_inputs

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", dest="order_type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()
    validate_inputs(args.symbol, args.side, args.order_type, args.quantity, args.price)

    client = BinanceFuturesClient().client
    order = place_order(client, args.symbol, args.side, args.order_type, args.quantity, args.price)

    print("Order placed successfully")
    print("Order ID:", order["orderId"])
    print("Status:", order["status"])

if __name__ == "__main__":
    main()
