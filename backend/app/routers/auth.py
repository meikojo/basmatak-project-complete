from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer
from sqlalchemy.orm import Session
from typing import Optional
import requests
import os
from dotenv import load_dotenv

from ..database import get_db
from ..models import User
from ..schemas import UserCreate, User as UserSchema
from ..auth import create_access_token, get_current_user
from .. import crud

load_dotenv()

router = APIRouter(prefix="/auth", tags=["authentication"])
security = HTTPBearer()

GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET")

@router.post("/google", response_model=dict)
async def google_auth(token: str, db: Session = Depends(get_db)):
    """Authenticate user with Google OAuth token"""
    try:
        google_response = requests.get(
            f"https://www.googleapis.com/oauth2/v1/userinfo?access_token={token}"
        )
        
        if google_response.status_code != 200:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid Google token"
            )
        
        google_user = google_response.json()
        
        user = crud.get_user_by_google_id(db, google_user["id"])
        
        if not user:
            user_create = UserCreate(
                email=google_user["email"],
                name=google_user["name"],
                google_id=google_user["id"],
                profile_picture=google_user.get("picture")
            )
            user = crud.create_user(db, user_create)
        
        access_token = create_access_token(data={"sub": str(user.id)})
        
        return {
            "access_token": access_token,
            "token_type": "bearer",
            "user": UserSchema.from_orm(user)
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Authentication failed: {str(e)}"
        )

@router.get("/me", response_model=UserSchema)
async def get_current_user_info(current_user: UserSchema = Depends(get_current_user)):
    """Get current user information"""
    if not current_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated"
        )
    return current_user

@router.post("/logout")
async def logout():
    """Logout user (client-side token removal)"""
    return {"message": "Logged out successfully"}
