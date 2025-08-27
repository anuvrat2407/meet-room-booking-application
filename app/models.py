from sqlalchemy import Column, String, DateTime, Text
from .db import Base
import uuid
from datetime import datetime

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(String, primary_key=True, default=lambda: f"b_{uuid.uuid4().hex[:8]}")
    start = Column(DateTime, nullable=False)
    end = Column(DateTime, nullable=False)
    title = Column(String(140), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    canceled_at = Column(DateTime, nullable=True)
