"""
Google Calendar API routes.
"""
from fastapi import APIRouter, HTTPException, Query
from app.models.calendar import MeetingRequest
from app.services.calendar_service import CalendarService


router = APIRouter()


@router.get("/google-calendar/freebusy")
def get_busy_slots(
    start_date: str = Query(..., example="2025-07-20"),
    end_date: str = Query(..., example="2025-07-21")
):
    """Get busy time slots from Google Calendar."""
    try:
        return CalendarService.get_busy_slots(start_date, end_date)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/google-calendar/schedule")
def schedule_meeting(req: MeetingRequest):
    """Schedule a meeting on Google Calendar with Meet link."""
    try:
        print("Received meeting data:", req.dict())
        return CalendarService.schedule_meeting(req)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Input Format Error: " + str(e))
