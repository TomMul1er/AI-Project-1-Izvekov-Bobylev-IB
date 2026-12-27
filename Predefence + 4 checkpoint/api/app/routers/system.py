from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def root():
    return {"message": "Air Quality API is running"}

@router.get("/info")
def get_info():
    return {
        "name": "Air Quality Prediction API",
        "description": "Предсказание категории качества воздуха по данным загрязнителей",
        "model": "RandomForestClassifier",
        "features": ["CO", "NO2", "O3", "PM10", "PM2.5", "SO2", "hour_sin", "hour_cos", "month_sin", "month_cos", "weekday_sin", "weekday_cos"]
    }

@router.get("/health")
def health():
    return {"status": "healthy"}