from sqlalchemy.orm import Session
from sqlalchemy import and_
from datetime import datetime
from . import models, schemas


def create_booking(db: Session, booking: models.Booking) -> models.Booking:
    db.add(booking)
    db.commit()
    db.refresh(booking)
    return booking


def get_booking(db: Session, booking_id: str) -> models.Booking | None:
    return db.query(models.Booking).filter(models.Booking.id == booking_id).first()


def cancel_booking(db: Session, booking_id: str) -> None:
    booking = db.query(models.Booking).filter(models.Booking.id == booking_id).first()
    if booking and booking.canceled_at is None:
        booking.canceled_at = datetime.utcnow()
        db.commit()


def check_overlap(db: Session, start: datetime, end: datetime) -> bool:
    return (
        db.query(models.Booking)
        .filter(
            models.Booking.canceled_at.is_(None),
            and_(models.Booking.start < end, models.Booking.end > start)
        )
        .first()
        is not None
    )


def get_bookings_in_range(db: Session, from_: datetime, to: datetime):
    return (
        db.query(models.Booking)
        .filter(
            models.Booking.canceled_at.is_(None),
            models.Booking.start < to,
            models.Booking.end > from_,
        )
        .order_by(models.Booking.start)
        .all()
    )
