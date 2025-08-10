from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import Optional

from ..database import get_db
from ..schemas import LifePlanCreate, LifePlan, User as UserSchema
from ..auth import get_current_user, generate_session_id
from ..ai_service import ai_service
from .. import crud

router = APIRouter(prefix="/life-planner", tags=["life-planner"])

@router.post("/generate", response_model=LifePlan)
async def generate_life_plan(
    plan_request: LifePlanCreate,
    db: Session = Depends(get_db),
    current_user: Optional[UserSchema] = Depends(get_current_user)
):
    """Generate AI-powered life plan"""
    try:
        language = "ar" if plan_request.user_input_ar else "en"
        user_input = plan_request.user_input_ar or plan_request.user_input_en
        
        if not user_input:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User input is required"
            )
        
        if not current_user and not plan_request.session_id:
            plan_request.session_id = generate_session_id()
        
        ai_response = await ai_service.generate_life_plan(user_input, language)
        
        user_id = current_user.id if current_user else None
        life_plan = crud.create_life_plan(db, plan_request, ai_response, user_id)
        
        return life_plan
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate life plan: {str(e)}"
        )

@router.get("/history", response_model=list[LifePlan])
async def get_life_plan_history(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db),
    current_user: UserSchema = Depends(get_current_user)
):
    """Get user's life plan history (authenticated users only)"""
    if not current_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication required"
        )
    
    plans = crud.get_user_life_plans(db, current_user.id, skip, limit)
    return plans
