from fastapi import HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session
from sqlalchemy.exc import OperationalError
from datetime import datetime
from . import crud, models, schemas
import uuid, time
from datetime import timezone

def create_booking_service(db: Session, payload: schemas.BookingCreate) -> models.Booking:
    if payload.start >= payload.end:
        raise HTTPException(status_code=400, detail="start must be before end")
    if not payload.title.strip():
        raise HTTPException(status_code=400, detail="title cannot be empty")

    retries = 3
    for attempt in range(retries):
        try:
            db.execute(text("BEGIN IMMEDIATE"))

            if crud.check_overlap(db, payload.start, payload.end):
                db.rollback()
                raise HTTPException(status_code=409, detail="Time slot already booked")

            booking = models.Booking(
                id=f"b_{uuid.uuid4().hex[:8]}",
                start=payload.start,
                end=payload.end,
                title=payload.title,
            )

            booking = crud.create_booking(db, booking)
            db.commit()
            return booking

        except OperationalError:
            db.rollback()
            if attempt < retries - 1:
                time.sleep(0.1)
                continue
            raise HTTPException(status_code=503, detail="Database busy, retry later")
        except:
            db.rollback()
            raise


def get_booking_service(db: Session, booking_id: str) -> models.Booking | None:
    return crud.get_booking(db, booking_id)


def cancel_booking_service(db: Session, booking_id: str) -> None:
    crud.cancel_booking(db, booking_id)


def get_availability_service(db: Session, from_: datetime, to: datetime) -> list[dict]:
    bookings = crud.get_bookings_in_range(db, from_, to)
    free_intervals = []
    cursor = from_.astimezone(timezone.utc)  # ensure UTC-aware

    for b in bookings:
        start = b.start.replace(tzinfo=timezone.utc) if b.start.tzinfo is None else b.start
        end = b.end.replace(tzinfo=timezone.utc) if b.end.tzinfo is None else b.end

        if cursor < start:
            free_intervals.append({"start": cursor, "end": start})
        cursor = max(cursor, end)

    to = to.astimezone(timezone.utc)
    if cursor < to:
        free_intervals.append({"start": cursor, "end": to})

    return free_intervals

