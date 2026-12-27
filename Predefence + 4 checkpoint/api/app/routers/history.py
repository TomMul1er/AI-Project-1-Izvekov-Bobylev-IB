from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from app.schemas import PredictionHistoryResponse
from app.database import get_db
from app.crud import get_predictions, delete_prediction_by_id
from app.auth import get_current_user

router = APIRouter()

@router.get("/history", response_model=list[PredictionHistoryResponse])
def get_history(
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user),
    limit: int = Query(default=10, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    prediction: str | None = Query(default=None)
):
    return get_predictions(db, limit=limit, offset=offset, prediction=prediction)

@router.delete("/history/{prediction_id}")
def delete_prediction(prediction_id: int, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    deleted = delete_prediction_by_id(db, prediction_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Предсказание не найдено")
    return {"message": "Предсказание успешно удалено"}