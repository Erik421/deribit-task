from fastapi import APIRouter, Query
from app.db.repository import PriceRepository

router = APIRouter()
repo = PriceRepository()

@router.get("/prices")
def get_all_prices(ticker: str = Query(...)):
    return repo.get_all(ticker)

@router.get("/prices/latest")
def get_latest_price(ticker: str = Query(...)):
    return repo.get_latest(ticker)

@router.get("/prices/filter")
def get_prices_by_date(
    ticker: str = Query(...),
    start: int = Query(...),
    end: int = Query(...)
):
    return repo.get_by_date(ticker, start, end)