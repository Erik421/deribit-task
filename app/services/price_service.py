import time
from app.services.deribit_client import DeribitClient
from app.db.repository import PriceRepository

class PriceService:
    def __init__(self) -> None:
        self.client = DeribitClient()
        self.repository = PriceRepository()

    async def fetch_and_save(self, ticker: str) -> None:
        price = await self.client.get_index_price(ticker)
        timestamp = int(time.time())
        self.repository.save(ticker, price, timestamp)