from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.deps import get_db, get_current_user
from app.models.maintenance import MaintenanceRecommendation

router = APIRouter(prefix="/maintenance", tags=["Maintenance"])

@router.get("")
def recommendations(db: Session = Depends(get_db), _=Depends(get_current_user)):
    return db.query(MaintenanceRecommendation).order_by(MaintenanceRecommendation.created_at.desc()).all()