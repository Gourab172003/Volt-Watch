from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.core.deps import get_db, get_current_user
from app.models.vehicle import Vehicle
from app.models.alert import Alert
from app.models.telemetry import Telemetry

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])

@router.get("/summary")
def summary(db: Session = Depends(get_db), _=Depends(get_current_user)):
    total_vehicles = db.query(func.count(Vehicle.id)).scalar() or 0
    open_alerts = db.query(func.count(Alert.id)).filter(Alert.status == "open").scalar() or 0
    avg_health = db.query(func.avg(Telemetry.health_score)).scalar() or 0
    avg_risk = db.query(func.avg(Telemetry.failure_risk_24h)).scalar() or 0
    return {
        "total_vehicles": total_vehicles,
        "open_alerts": open_alerts,
        "avg_health_score": round(float(avg_health), 2),
        "avg_failure_risk_24h": round(float(avg_risk), 2)
    }