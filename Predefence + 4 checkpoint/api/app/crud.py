from sqlalchemy.orm import Session
from app.models import PredictionHistory

def save_prediction(db: Session, input_data: dict, prediction: str):
    new_prediction = PredictionHistory(input_data=input_data, prediction=prediction)
    db.add(new_prediction)
    db.commit()
    db.refresh(new_prediction)
    return new_prediction

def get_predictions(db: Session, limit: int = 10, offset: int = 0, prediction: str | None = None):
    query = db.query(PredictionHistory)
    if prediction:
        query = query.filter(PredictionHistory.prediction == prediction)
    return (query.order_by(PredictionHistory.id.desc()).offset(offset).limit(limit).all())

def delete_prediction_by_id(db: Session, prediction_id: int):
    prediction = (db.query(PredictionHistory).filter(PredictionHistory.id == prediction_id).first())
    if prediction is None:
        return False
    db.delete(prediction)
    db.commit()
    return True