from fastapi import APIRouter, Depends, status, Header, Request
from sqlalchemy.orm import Session

from app import schemas
from ..db import get_db
from ..controllers import bookings_controller

router = APIRouter(prefix="/v1/bookings", tags=["bookings"])


@router.post("", status_code=status.HTTP_201_CREATED, response_model=schemas.BookingResponse)
def create_booking(payload: schemas.BookingCreate, db: Session = Depends(get_db), request: Request = None):
    return bookings_controller.create_booking_controller(payload, db, request)



@router.get("/{booking_id}")
def get_booking(booking_id: str, db: Session = Depends(get_db), request: Request = None):
    return bookings_controller.get_booking_controller(booking_id, db, request)


@router.delete("/{booking_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_booking(
    booking_id: str,
    db: Session = Depends(get_db),
    request: Request = None,
    idempotency_key: str | None = Header(None, alias="Idempotency-Key"),
):
    return bookings_controller.delete_booking_controller(booking_id, db, idempotency_key, request)
