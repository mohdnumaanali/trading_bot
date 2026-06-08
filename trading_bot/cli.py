import typer
from bot.client import BinanceClient
from bot.orders import execute_order
from bot.validators import validate_order
import bot.logging_config  # initializes logging

app = typer.Typer()

@app.command()
def trade(symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    api_key = "YOUR_API_KEY"
    api_secret = "YOUR_API_SECRET"

    try:
        validate_order(symbol, side, order_type, quantity, price)
        client = BinanceClient(api_key, api_secret)
        execute_order(client, symbol, side, order_type, quantity, price)
    except Exception as e:
        print(f"❌ Validation or Execution Error: {e}")

if __name__ == "__main__":
    app()
