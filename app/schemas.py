from pydantic import BaseModel, Field
from datetime import datetime

class BookingCreate(BaseModel):
    start: datetime
    end: datetime
    title: str = Field(..., min_length=1, max_length=140)
    idempotency_key: str = Field(..., min_length=1)

class BookingResponse(BaseModel):
    booking_id: str
    start: datetime
    end: datetime
    title: str
    created_at: datetime
    canceled_at: datetime | None = None
