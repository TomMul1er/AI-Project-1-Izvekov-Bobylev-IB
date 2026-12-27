from fastapi import APIRouter, HTTPException
from app.schemas import TokenRequest, TokenResponse
from app.auth import API_USERNAME, API_PASSWORD, create_access_token

router = APIRouter()

@router.post("/token", response_model=TokenResponse)
def login(data: TokenRequest):
    if data.username != API_USERNAME or data.password != API_PASSWORD:
        raise HTTPException(status_code=401, detail="Неверный логин или пароль")
    token = create_access_token(data.username)
    return TokenResponse(access_token=token, token_type="bearer")