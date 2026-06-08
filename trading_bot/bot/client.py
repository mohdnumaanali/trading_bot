from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException

class BinanceClient:
    def __init__(self, api_key, api_secret):
        self.client = Client(api_key, api_secret, testnet=True)

    def place_order(self, symbol, side, order_type, quantity, price=None):
        try:
            params = {
                "symbol": symbol,
                "side": side,
                "type": order_type,
                "quantity": quantity
            }
            if order_type == "LIMIT":
                params["price"] = price
                params["timeInForce"] = "GTC"
            response = self.client.futures_create_order(**params)
            return response
        except (BinanceAPIException, BinanceRequestException) as e:
            raise Exception(f"API Error: {e.message}")
        except Exception as e:
            raise Exception(f"Unexpected Error: {str(e)}")
