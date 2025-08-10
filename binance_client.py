from binance.um_futures import UMFutures

API_KEY = "YOUR_TESTNET_API_KEY"
API_SECRET = "YOUR_TESTNET_SECRET_KEY"

def get_client():
    return UMFutures(
        key=API_KEY,
        secret=API_SECRET,
        base_url="https://testnet.binancefuture.com"
    )