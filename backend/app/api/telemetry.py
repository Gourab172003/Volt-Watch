from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import desc
from pydantic import BaseModel
from app.core.deps import get_db, get_current_user
from app.models.telemetry import Telemetry
from app.models.alert import Alert
from app.models.maintenance import MaintenanceRecommendation
from app.models.vehicle import Vehicle
from app.services.scoring import compute_health_score
from app.services.predictor import predict_failure_risk_24h
from app.services.anomaly import detect_anomaly

router = APIRouter(prefix="/telemetry", tags=["Telemetry"])

class TelemetryIn(BaseModel):
    vehicle_id: int
    battery_soc: float
    battery_temp_c: float
    motor_temp_c: float
    voltage_v: float
    current_a: float

@router.post("")
def ingest(payload: TelemetryIn, db: Session = Depends(get_db), _=Depends(get_current_user)):
    vehicle = db.query(Vehicle).filter(Vehicle.id == payload.vehicle_id).first()
    if not vehicle:
        return {"ok": False, "message": "Vehicle not found"}

    health = compute_health_score(payload.battery_temp_c, payload.motor_temp_c, payload.voltage_v, payload.current_a)
    risk = predict_failure_risk_24h(health, payload.battery_temp_c, payload.motor_temp_c)

    row = Telemetry(
        vehicle_id=payload.vehicle_id,
        battery_soc=payload.battery_soc,
        battery_temp_c=payload.battery_temp_c,
        motor_temp_c=payload.motor_temp_c,
        voltage_v=payload.voltage_v,
        current_a=payload.current_a,
        health_score=health,
        failure_risk_24h=risk,
    )
    db.add(row)

    is_anomaly, msg = detect_anomaly(payload.battery_temp_c, payload.motor_temp_c, payload.voltage_v, payload.current_a)
    if is_anomaly:
        db.add(Alert(
            vehicle_id=payload.vehicle_id,
            severity="critical" if risk > 70 else "warning",
            title="Predictive Anomaly Detected",
            message=msg,
            status="open"
        ))
        db.add(MaintenanceRecommendation(
            vehicle_id=payload.vehicle_id,
            recommendation="Inspect battery thermal behavior and motor load. Schedule preventive maintenance within 24 hours.",
            priority="high" if risk > 70 else "medium"
        ))

    db.commit()
    return {"ok": True, "health_score": round(health, 2), "failure_risk_24h": round(risk, 2)}

@router.get("/vehicle/{vehicle_id}")
def latest_vehicle_telemetry(vehicle_id: int, db: Session = Depends(get_db), _=Depends(get_current_user)):
    rows = (
        db.query(Telemetry)
        .filter(Telemetry.vehicle_id == vehicle_id)
        .order_by(desc(Telemetry.timestamp))
        .limit(30)
        .all()
    )
    return rows