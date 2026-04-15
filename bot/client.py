import requests
import time
import hmac
import hashlib
from bot.logging_config import logger

# Changed to Spot Testnet Base URL
BASE_URL = "https://testnet.binance.vision"

class BinanceClient:
    def __init__(self, api_key: str, secret_key: str):
        self.api_key = api_key
        self.secret_key = secret_key
        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key
        })

    def _generate_signature(self, params: dict) -> str:
        query_string = "&".join(f"{k}={v}" for k, v in params.items())
        signature = hmac.new(
            self.secret_key.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256
        ).hexdigest()
        return signature

    def _get_timestamp(self) -> int:
        return int(time.time() * 1000)

    def place_order(self, symbol: str, side: str, order_type: str, quantity: float, price: float = None) -> dict:
        # Changed endpoint from /fapi/v1/order to /api/v3/order for Spot
        endpoint = "/api/v3/order"
        
        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
            "timestamp": self._get_timestamp()
        }

        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        params["signature"] = self._generate_signature(params)
        
        logger.info(f"Placing order: {params}")

        try:
            response = self.session.post(f"{BASE_URL}{endpoint}", params=params)
            response.raise_for_status()
            data = response.json()
            logger.info(f"Order response: {data}")
            return data
        except requests.exceptions.RequestException as e:
            logger.error(f"API error: {e}")
            raise