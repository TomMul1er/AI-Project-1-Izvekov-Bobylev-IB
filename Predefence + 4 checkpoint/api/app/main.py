from fastapi import FastAPI
from app.database import Base, engine
from app import models
from app.routers import system, predictions, history, auth

app = FastAPI(title="Air Quality Prediction API", description="API для предсказания категории качества воздуха", version="1.0.0")

@app.on_event("startup")
def create_tables():
    Base.metadata.create_all(bind=engine)

app.include_router(system.router)
app.include_router(predictions.router)
app.include_router(history.router)
app.include_router(auth.router)