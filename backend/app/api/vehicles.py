from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.deps import get_db, get_current_user
from app.models.vehicle import Vehicle

router = APIRouter(prefix="/vehicles", tags=["Vehicles"])

@router.get("")
def list_vehicles(db: Session = Depends(get_db), _=Depends(get_current_user)):
    rows = db.query(Vehicle).all()
    return rows