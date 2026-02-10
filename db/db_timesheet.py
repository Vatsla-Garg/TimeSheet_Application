from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException, status
from db.models import DbTimesheetEntry, DbUser, DbProject, DbTimesheet
from schemas import TimesheetBase, TimesheetSubmit
from enums import TimesheetStatus
from datetime import date



def is_valid_iso_week(year: int, week: int) -> bool:
    try:
        date.fromisocalendar(year, week, 1)
        return True
    except ValueError:
        return False

def create_timesheet(db: Session, request: TimesheetBase, employee_id: int) -> DbTimesheet:
    """Create a new timesheet """
    if not is_valid_iso_week(request.year, request.week_number):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid ISO week or year number"
        )

    new_timesheet = DbTimesheet(
        employee_id=employee_id,
        week_number = request.week_number,
        year = request.year
    )
    try:
        db.add(new_timesheet)
        db.commit()
        db.refresh(new_timesheet)
        return new_timesheet

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Timesheet already exists for week {request.week_number}, {request.year}"
        )
