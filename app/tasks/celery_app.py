import asyncio
from celery import Celery
from app.core.config import REDIS_URL
from app.services.price_service import PriceService

celery_app = Celery(
    "crypto_tasks",
    broker=REDIS_URL,
    backend=REDIS_URL
)

price_service = PriceService()

@celery_app.task
def fetch_prices() -> None:
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(price_service.fetch_and_save("btc_usd"))
    loop.run_until_complete(price_service.fetch_and_save("eth_usd"))
    loop.close()

celery_app.conf.beat_schedule = {
    "fetch-every-minute": {
        "task": "app.tasks.celery_app.fetch_prices",
        "schedule": 60.0,
    }
}