from fastapi import FastAPI
from app.api.routes import router
from app.db.models import Base
from app.db.session import engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Crypto Price API")

app.include_router(router)