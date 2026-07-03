from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.deps import get_db, get_current_user
from app.models.alert import Alert

router = APIRouter(prefix="/alerts", tags=["Alerts"])

@router.get("")
def list_alerts(db: Session = Depends(get_db), _=Depends(get_current_user)):
    return db.query(Alert).order_by(Alert.created_at.desc()).all()