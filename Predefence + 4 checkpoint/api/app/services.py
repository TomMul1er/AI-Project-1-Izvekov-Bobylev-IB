from pathlib import Path
import math
import joblib
import pandas as pd
from app.schemas import ForwardRequest

model_path = Path(__file__).resolve().parent.parent / "models" / "air_quality_model.joblib"
model_data = joblib.load(model_path)

preprocessor = model_data["preprocessor"]
model = model_data["model"]
features = model_data["features"]

categories = {
    1: "Хорошее",
    2: "Удовлетворительное",
    3: "Умеренное",
    4: "Плохое",
    5: "Очень плохое",
    6: "Крайне плохое"
}


def predict_air_quality(data: ForwardRequest) -> str:
    timestamp = data.timestamp
    input_data = {
        "CO": data.CO,
        "NO2": data.NO2,
        "O3": data.O3,
        "PM10": data.PM10,
        "PM2.5": data.PM2_5,
        "SO2": data.SO2,

        "hour_sin": math.sin(2 * math.pi * timestamp.hour / 24),
        "hour_cos": math.cos(2 * math.pi * timestamp.hour / 24),

        "month_sin": math.sin(2 * math.pi * (timestamp.month - 1) / 12),
        "month_cos": math.cos(2 * math.pi * (timestamp.month - 1) / 12),

        "weekday_sin": math.sin(2 * math.pi * timestamp.weekday() / 7),
        "weekday_cos": math.cos(2 * math.pi * timestamp.weekday() / 7)
    }
    input_df = pd.DataFrame([input_data], columns=features)
    prepared_data = preprocessor.transform(input_df)
    prediction = int(model.predict(prepared_data)[0])
    return categories[prediction]