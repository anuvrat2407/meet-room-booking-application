from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
from ..db import get_db
from ..controllers import availability_controller

router = APIRouter(prefix="/v1/availability", tags=["availability"])

@router.get("")
def get_availability(
    from_: datetime = Query(..., alias="from"),
    to: datetime = Query(..., alias="to"),
    db: Session = Depends(get_db),
):
    if from_ >= to:
        raise HTTPException(status_code=400, detail="from must be before to")

    return availability_controller.get_availability_controller(db, from_, to)
