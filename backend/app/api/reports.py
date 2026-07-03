from fastapi import APIRouter, Depends
from fastapi.responses import PlainTextResponse
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime
from app.core.deps import get_db, get_current_user
from app.models.vehicle import Vehicle
from app.models.alert import Alert
from app.models.telemetry import Telemetry

router = APIRouter(prefix="/reports", tags=["Reports"])

@router.get("/summary.txt", response_class=PlainTextResponse)
def export_text_report(db: Session = Depends(get_db), _=Depends(get_current_user)):
    total_vehicles = db.query(func.count(Vehicle.id)).scalar() or 0
    open_alerts = db.query(func.count(Alert.id)).filter(Alert.status == "open").scalar() or 0
    avg_health = db.query(func.avg(Telemetry.health_score)).scalar() or 0
    avg_risk = db.query(func.avg(Telemetry.failure_risk_24h)).scalar() or 0

    content = f"""
Volt-Watch Fleet Summary Report
Generated At: {datetime.utcnow().isoformat()} UTC

Total Vehicles: {total_vehicles}
Open Alerts: {open_alerts}
Average Health Score: {round(float(avg_health), 2)}%
Average Failure Risk (24h): {round(float(avg_risk), 2)}%

Interpretation:
- Higher health score means better battery + motor condition.
- Risk above 70% requires immediate preventive maintenance.
"""
    return content.strip()