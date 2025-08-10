import argparse
from binance_client import get_client
import logging

# Set up logging
logging.basicConfig(
    filename="futures_bot.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def place_order(symbol, side, order_type, quantity, price=None):
    client = get_client()
    try:
        if order_type.upper() == "MARKET":
            response = client.new_order(
                symbol=symbol,
                side=side.upper(),
                type="MARKET",
                quantity=quantity
            )
        elif order_type.upper() == "LIMIT":
            if price is None:
                raise ValueError("Price is required for LIMIT orders")
            response = client.new_order(
                symbol=symbol,
                side=side.upper(),
                type="LIMIT",
                timeInForce="GTC",
                quantity=quantity,
                price=price
            )
        else:
            raise ValueError(f"Unsupported order type: {order_type}")

        logging.info(f"Order placed: {response}")
        print("✅ Order placed successfully:", response)

    except Exception as e:
        logging.error(f"Error placing order: {e}")
        print("❌ Error placing order:", e)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Binance Futures Order Bot")

    parser.add_argument("--symbol", default="BTCUSDT", help="Trading pair")
    parser.add_argument("--side", default="BUY", help="Order side (BUY/SELL)")
    parser.add_argument("--type", default="MARKET", help="Order type (MARKET/LIMIT)")
    parser.add_argument("--quantity", type=float, default=0.001, help="Order quantity")
    parser.add_argument("--price", type=float, default=None, help="Price for LIMIT orders")

    args = parser.parse_args()

    place_order(args.symbol, args.side, args.type, args.quantity, args.price)