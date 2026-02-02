"""
Google Calendar service for meeting management.
"""
import uuid
import pytz
from datetime import datetime, timedelta
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request as GoogleRequest
from googleapiclient.discovery import build
from app.core.config import settings
from app.core.constants import GOOGLE_SCOPES, DEFAULT_MEETING_DURATION_MINUTES
from app.models.calendar import MeetingRequest


class CalendarService:
    """Service for Google Calendar operations."""
    
    @staticmethod
    def _get_credentials() -> Credentials:
        """Get and refresh Google Calendar credentials."""
        creds = Credentials(
            token=settings.GOOGLE_ACCESS_TOKEN,
            refresh_token=settings.GOOGLE_REFRESH_TOKEN,
            token_uri="https://oauth2.googleapis.com/token",
            client_id=settings.GOOGLE_CLIENT_ID,
            client_secret=settings.GOOGLE_CLIENT_SECRET,
            scopes=GOOGLE_SCOPES,
        )
        
        if creds.expired and creds.refresh_token:
            creds.refresh(GoogleRequest())
        
        return creds
    
    @staticmethod
    def get_busy_slots(start_date: str, end_date: str) -> dict:
        """
        Get busy time slots from calendar.
        
        Args:
            start_date: Start date in YYYY-MM-DD format
            end_date: End date in YYYY-MM-DD format
            
        Returns:
            Dictionary with busy slots
        """
        creds = CalendarService._get_credentials()
        service = build("calendar", "v3", credentials=creds)
        
        body = {
            "timeMin": start_date,
            "timeMax": end_date,
            "timeZone": settings.TIMEZONE,
            "items": [{"id": "primary"}]
        }
        
        response = service.freebusy().query(body=body).execute()
        busy_slots = response["calendars"]["primary"]["busy"]
        
        return {"busy": busy_slots}
    
    @staticmethod
    def schedule_meeting(req: MeetingRequest) -> dict:
        """
        Schedule a meeting on Google Calendar.
        
        Args:
            req: Meeting request details
            
        Returns:
            Dictionary with meeting links
        """
        creds = CalendarService._get_credentials()
        service = build("calendar", "v3", credentials=creds)
        
        # Parse time
        start = datetime.strptime(f"{req.date} {req.time.upper()}", "%Y-%m-%d %I:%M %p")
        start = pytz.timezone(settings.TIMEZONE).localize(start)
        end = start + timedelta(minutes=DEFAULT_MEETING_DURATION_MINUTES)
        
        # Build attendees list
        attendees = [
            {"email": "bizdev@notionhive.com"},
            {"email": req.user_email}
        ]
        if req.guest_emails:
            attendees += [{"email": guest} for guest in req.guest_emails]
        
        # Build meeting description with user details
        description_parts = []
        if req.description:
            description_parts.append(req.description)
        
        description_parts.append("\n\n--- Attendee Information ---")
        if req.user_name:
            description_parts.append(f"Name: {req.user_name}")
        if req.company_name:
            description_parts.append(f"Company: {req.company_name}")
        if req.user_phone:
            description_parts.append(f"Phone: {req.user_phone}")
        description_parts.append(f"Email: {req.user_email}")
        description_parts.append("\nScheduled via NH Chatbot")
        
        meeting_description = "\n".join(description_parts)
        
        # Create event
        event = {
            "summary": req.summary or "Meeting with Notionhive",
            "description": meeting_description,
            "start": {"dateTime": start.isoformat(), "timeZone": settings.TIMEZONE},
            "end": {"dateTime": end.isoformat(), "timeZone": settings.TIMEZONE},
            "attendees": attendees,
            "conferenceData": {
                "createRequest": {
                    "requestId": str(uuid.uuid4()),
                    "conferenceSolutionKey": {"type": "hangoutsMeet"},
                }
            },
        }
        
        event_result = service.events().insert(
            calendarId="primary",
            body=event,
            conferenceDataVersion=1,
            sendUpdates="all",
        ).execute()
        
        return {
            "message": "Meeting scheduled successfully!",
            "event_link": event_result.get("htmlLink"),
            "meet_link": event_result.get("conferenceData", {}).get("entryPoints", [{}])[0].get("uri", "No Meet link")
        }
