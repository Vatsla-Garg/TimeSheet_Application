from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from db.database import get_db
from db import db_timesheet
from schemas import TimesheetBase, TimesheetDisplay, TimesheetSubmit
from auth.oauth2 import get_current_user
from db.models import DbUser
from enums import UserRole
from typing import List

router = APIRouter(
    prefix="/timesheet",
    tags=["timesheet"]
)


@router.post("/", status_code=status.HTTP_201_CREATED, response_model= TimesheetDisplay)
def create_timesheet(
    request: TimesheetBase,
    db: Session = Depends(get_db),
    current_user: DbUser = Depends(get_current_user)
):
    """
    Create a new timesheet entry for the authenticated user
    """
    return db_timesheet.create_timesheet(db, request, current_user.id)
