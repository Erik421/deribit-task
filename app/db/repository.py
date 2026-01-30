from typing import List, Optional
from app.db.session import SessionLocal
from app.db.models import Price

class PriceRepository:

    def save(self, ticker: str, price: float, timestamp: int) -> None:
        db = SessionLocal()
        try:
            record = Price(
                ticker=ticker,
                price=price,
                timestamp=timestamp
            )
            db.add(record)
            db.commit()
        finally:
            db.close()

    def get_all(self, ticker: str) -> List[Price]:
        db = SessionLocal()
        try:
            return db.query(Price).filter(Price.ticker == ticker).all()
        finally:
            db.close()

    def get_latest(self, ticker: str) -> Optional[Price]:
        db = SessionLocal()
        try:
            return (
                db.query(Price)
                .filter(Price.ticker == ticker)
                .order_by(Price.timestamp.desc())
                .first()
            )
        finally:
            db.close()

    def get_by_date(
        self,
        ticker: str,
        start: int,
        end: int
    ) -> List[Price]:
        db = SessionLocal()
        try:
            return (
                db.query(Price)
                .filter(Price.ticker == ticker)
                .filter(Price.timestamp.between(start, end))
                .all()
            )
        finally:
            db.close()