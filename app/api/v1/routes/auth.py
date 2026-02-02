"""
Authentication API routes for Google OAuth.
"""
from fastapi import APIRouter, Request, HTTPException
from fastapi.responses import RedirectResponse
from google_auth_oauthlib.flow import Flow
from app.core.config import settings
from app.core.constants import GOOGLE_SCOPES


router = APIRouter()


@router.get("/auth/login")
def login():
    """Initiate Google OAuth login flow."""
    flow = Flow.from_client_config(
        {
            "web": {
                "client_id": settings.GOOGLE_CLIENT_ID,
                "client_secret": settings.GOOGLE_CLIENT_SECRET,
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": "https://oauth2.googleapis.com/token",
                "redirect_uris": [settings.REDIRECT_URI],
            }
        },
        scopes=GOOGLE_SCOPES
    )
    flow.redirect_uri = settings.REDIRECT_URI
    auth_url, _ = flow.authorization_url(prompt='consent', include_granted_scopes='true')
    return RedirectResponse(auth_url)


@router.get("/auth/callback")
async def auth_callback(request: Request):
    """Handle Google OAuth callback."""
    code = request.query_params.get("code")
    flow = Flow.from_client_config(
        {
            "web": {
                "client_id": settings.GOOGLE_CLIENT_ID,
                "client_secret": settings.GOOGLE_CLIENT_SECRET,
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": "https://oauth2.googleapis.com/token",
                "redirect_uris": [settings.REDIRECT_URI],
            }
        },
        scopes=GOOGLE_SCOPES
    )
    flow.redirect_uri = settings.REDIRECT_URI
    try:
        flow.fetch_token(code=code)
        credentials = flow.credentials
        return {
            "access_token": credentials.token,
            "refresh_token": credentials.refresh_token,
            "expiry": credentials.expiry.isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch token: {e}")
