from fastapi import Request, HTTPException
from sqlalchemy.orm import Session
from .. import services, schemas


def create_booking_controller(payload: schemas.BookingCreate, db: Session, request: Request):
    redis_client = request.app.state.redis

    # Check cache
    cached = redis_client.get(payload.idempotency_key)
    if cached:
        return schemas.BookingResponse.model_validate_json(cached)

    booking = services.create_booking_service(db, payload)

    response = schemas.BookingResponse(
        booking_id=booking.id,
        start=booking.start,
        end=booking.end,
        title=booking.title,
        created_at=booking.created_at,
        canceled_at=booking.canceled_at,
    )

    redis_client.set(payload.idempotency_key, response.model_dump_json(), ex=3600)
    return response



def get_booking_controller(booking_id: str, db: Session, request: Request):
    booking = services.get_booking_service(db, booking_id)
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")

    return schemas.BookingResponse(
        booking_id=booking.id,
        start=booking.start,
        end=booking.end,
        title=booking.title,
        created_at=booking.created_at,
        canceled_at=booking.canceled_at,
    )


def delete_booking_controller(
    booking_id: str, db: Session, idempotency_key: str | None, request: Request
):
    redis_client = request.app.state.redis

    if idempotency_key:
        cached = redis_client.get(idempotency_key)
        if cached:
            return None  # consistent 204 response

    services.cancel_booking_service(db, booking_id)

    if idempotency_key:
        redis_client.set(idempotency_key, "{}", ex=3600)

    return None
