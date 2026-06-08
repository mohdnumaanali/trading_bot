import logging

def execute_order(client, symbol, side, order_type, quantity, price=None):
    try:
        response = client.place_order(symbol, side, order_type, quantity, price)
        logging.info(f"Order placed successfully: {response}")
        print("\n✅ Order Summary:")
        print(f"Symbol: {symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Quantity: {quantity}")
        if price:
            print(f"Price: {price}")
        print("\n📦 Response Details:")
        print(f"Order ID: {response['orderId']}")
        print(f"Status: {response['status']}")
        print(f"Executed Qty: {response.get('executedQty', 'N/A')}")
        print(f"Avg Price: {response.get('avgPrice', 'N/A')}")
    except Exception as e:
        logging.error(f"Order failed: {e}")
        print(f"❌ Error placing order: {e}")
