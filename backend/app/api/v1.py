from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import List
import datetime

router = APIRouter()

class Vitals(BaseModel):
    user_id: str = Field(..., example="user-123")
    timestamp: datetime.datetime
    heart_rate: int
    spo2: float
    systolic: int
    diastolic: int

@router.get('/health')
def health_check():
    return {'status':'ok'}

@router.post('/vitals', status_code=201)
def ingest_vitals(data: Vitals):
    # placeholder: in production you'd write to MongoDB / message queue
    # Here we just return the payload to simulate ingestion
    return {"received": data.dict()}
