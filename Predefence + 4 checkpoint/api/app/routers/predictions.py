from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas import ForwardRequest, ForwardResponse
from app.services import predict_air_quality
from app.database import get_db
from app.crud import save_prediction

router = APIRouter()

@router.post("/forward", response_model=ForwardResponse)
def forward(data: ForwardRequest, db: Session = Depends(get_db)):
    prediction = predict_air_quality(data)
    input_data = data.model_dump(mode="json", by_alias=True)
    save_prediction(db, input_data, prediction)
    return ForwardResponse(prediction=prediction)