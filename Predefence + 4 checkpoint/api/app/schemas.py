from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict

class ForwardRequest(BaseModel):
    CO: float
    NO2: float
    O3: float
    PM10: float
    PM2_5: float = Field(alias="PM2.5")
    SO2: float
    timestamp: datetime

class ForwardResponse(BaseModel):
    prediction: str

class PredictionHistoryResponse(BaseModel):
    id: int
    input_data: dict[str, float | str]
    prediction: str
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

class TokenRequest(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str