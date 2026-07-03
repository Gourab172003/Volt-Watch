import random
from sqlalchemy.orm import Session
from app.models.vehicle import Vehicle
from app.models.telemetry import Telemetry
from app.models.alert import Alert
from app.models.maintenance import MaintenanceRecommendation
from app.services.scoring import compute_health_score
from app.services.predictor import predict_failure_risk_24h
from app.services.anomaly import detect_anomaly

def run_seed_simulation(db: Session, cycles: int = 20):
    vehicles = db.query(Vehicle).all()
    if not vehicles:
        return

    for _ in range(cycles):
        for v in vehicles:
            battery_soc = round(random.uniform(20, 95), 2)
            battery_temp = round(random.uniform(28, 52), 2)
            motor_temp = round(random.uniform(35, 88), 2)
            voltage = round(random.uniform(39, 58), 2)
            current = round(random.uniform(8, 50), 2)

            health = compute_health_score(battery_temp, motor_temp, voltage, current)
            risk = predict_failure_risk_24h(health, battery_temp, motor_temp)

            t = Telemetry(
                vehicle_id=v.id,
                battery_soc=battery_soc,
                battery_temp_c=battery_temp,
                motor_temp_c=motor_temp,
                voltage_v=voltage,
                current_a=current,
                health_score=health,
                failure_risk_24h=risk,
            )
            db.add(t)

            is_anomaly, msg = detect_anomaly(battery_temp, motor_temp, voltage, current)
            if is_anomaly:
                db.add(Alert(
                    vehicle_id=v.id,
                    severity="critical" if risk > 70 else "warning",
                    title="Simulated Predictive Alert",
                    message=msg,
                    status="open"
                ))
                db.add(MaintenanceRecommendation(
                    vehicle_id=v.id,
                    recommendation="Recommended check: battery thermal, motor current draw, connector integrity.",
                    priority="high" if risk > 70 else "medium"
                ))
    db.commit()