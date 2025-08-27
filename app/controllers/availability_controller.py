from sqlalchemy.orm import Session
from datetime import datetime
from .. import services

def get_availability_controller(db: Session, from_: datetime, to: datetime):
    free_intervals = services.get_availability_service(db, from_, to)
    return {"free": free_intervals}
